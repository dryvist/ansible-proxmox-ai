"""Keep the prepared vLLM sweep under the card's memory budget."""

from __future__ import annotations

from math import floor
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTRY_FILES = (
    REPO_ROOT / "llm-models.d/60-gpu.yml",
    REPO_ROOT / "llm-models.d/61-gpu-sweeps.yml",
    REPO_ROOT / "llm-models.d/62-gpu-matrix.yml",
)
ARTIFACT_FILES = tuple(sorted((REPO_ROOT / "llm-models.d").glob("*artifacts*.yml")))
PROFILE_DIR = REPO_ROOT / "roles/vllm_serving/defaults/main"
GIB = 2**30
GPU_MEMORY_GIB = 96
HOST_MEMORY_RESERVE_GIB = 64
# Sanitized from the production vLLM unit's non-default-args journal output on
# 2026-10-07, with utilization lowered to share the card with the small guest;
# paths, host and address are intentionally omitted. max_model_len tracks the
# repo's medium-a profile between live re-captures.
TARGET_MEDIUM_A_ARGS = {
    "max_model_len": 200000,
    "max_num_seqs": 8,
    "gpu_memory_utilization": 0.85,
    "linear_backend": "b12x",
}


def _profiles() -> dict:
    core = yaml.safe_load((PROFILE_DIR / "10-profiles.yml").read_text(encoding="utf-8"))[
        "vllm_serving_profiles_core"
    ]
    families = yaml.safe_load((PROFILE_DIR / "11-profile-families.yml").read_text(encoding="utf-8"))[
        "vllm_serving_profiles_specialized"
    ]
    return {**core, **families}


def _artifacts() -> list[dict]:
    return [
        artifact
        for path in ARTIFACT_FILES
        for key, values in yaml.safe_load(path.read_text(encoding="utf-8")).items()
        if key.startswith("_llm_model_artifacts") or key.endswith("_artifacts")
        for artifact in values
    ]


def test_current_vllm_profiles_keep_their_context_and_slot_defaults():
    profiles = _profiles()
    assert profiles["medium-a"]["max_num_seqs"] == 8
    assert (profiles["medium-a"]["max_model_len"], profiles["medium-a"]["kv_cache_dtype"]) == (
        200000,
        "auto",
    )
    assert (profiles["qwen36-35b-a3b"]["max_model_len"], profiles["qwen36-35b-a3b"]["max_num_seqs"]) == (
        32768,
        4,
    )
    assert {
        key: profiles["medium-a"][key] for key in TARGET_MEDIUM_A_ARGS
    } == TARGET_MEDIUM_A_ARGS


def test_candidate_profiles_fit_the_96_gib_memory_screen_and_stay_inactive():
    profiles = _profiles()
    entries = [
        entry
        for path in REGISTRY_FILES
        for key, values in yaml.safe_load(path.read_text(encoding="utf-8")).items()
        if key.startswith("_llm_registry_gpu")
        for entry in values
    ]
    artifacts = _artifacts()
    artifacts_by_id = {artifact["artifact_id"]: artifact for artifact in artifacts}
    entries_by_profile = {entry["profile"]: entry for entry in entries}
    candidate_profiles = {
        name for name, profile in profiles.items() if "memory_screen_reserve_gib" in profile
    }

    assert candidate_profiles

    for name in candidate_profiles:
        profile = profiles[name]
        if name not in entries_by_profile:
            assert profile.get("enabled", True) is False
            continue
        entry = entries_by_profile[name]
        artifact = artifacts_by_id[entry["artifact_id"]]
        assert entry["enabled"] is False
        assert entry["servable"] is False
        assert entry["max_parallel_requests"] == (
            64
            if entry["client_model_id"].startswith("gpu-sweep-") or name == "medium-a"
            else profile["max_num_seqs"]
        )
        assert entry["context_window"] + entry["max_output_tokens"] == profile["max_model_len"]

        gpu_resident_size = artifact.get("gpu_resident_size_bytes", artifact["model_store_size_bytes"])
        gpu_resident_size += sum(
            artifacts_by_id[artifact_id]["model_store_size_bytes"]
            for artifact_id in entry.get("required_artifact_ids", [])
        )
        dtype_scale = 0.5 if profile["kv_cache_dtype"] == "fp8" else 1.0
        assert profile["kv_cache_dtype"] in {"auto", "fp8"}
        required_tokens = profile["max_model_len"]
        if profile.get("memory_screen_prompt_lengths"):
            required_tokens = (
                max(profile["memory_screen_prompt_lengths"])
                + profile["memory_screen_output_tokens"]
            ) * profile["max_num_seqs"]
        elif (
            name.startswith(("flash-next-262k-", "nemotron-lightning-1m-"))
            or "mtp" in name
            or name in {"nemotron-lightning-256k-8-fp8", "nemotron-super-vl-64k-8"}
        ):
            required_tokens *= profile["max_num_seqs"]
        total_kv_gib = (
            artifact["kv_cache_bytes_per_token_bf16"]
            * required_tokens
            * dtype_scale
            / GIB
        )
        kv_offloading_gib = profile.get("kv_offloading_size", 0)
        gpu_kv_gib = max(0, total_kv_gib - kv_offloading_gib)
        pool_token_capacity = floor(
            (GPU_MEMORY_GIB * profile["gpu_memory_utilization"]
             - gpu_resident_size / GIB
             - profile["memory_screen_reserve_gib"]
             + kv_offloading_gib)
            * GIB
            / (artifact["kv_cache_bytes_per_token_bf16"] * dtype_scale)
        )
        checkpoint_gib = gpu_resident_size / GIB
        reserve_gib = profile["memory_screen_reserve_gib"]
        estimated_gib = checkpoint_gib + gpu_kv_gib + reserve_gib
        budget_gib = GPU_MEMORY_GIB * profile["gpu_memory_utilization"]
        assert required_tokens <= pool_token_capacity, (
            name, required_tokens, pool_token_capacity
        )
        assert estimated_gib <= budget_gib, (name, estimated_gib, budget_gib, pool_token_capacity)
        if kv_offloading_gib:
            ple_bytes = artifact["model_store_size_bytes"] - artifact.get(
                "gpu_resident_size_bytes", artifact["model_store_size_bytes"]
            )
            assert (ple_bytes / GIB) + kv_offloading_gib <= HOST_MEMORY_RESERVE_GIB


def test_qwen4_primary_profile_uses_the_declared_shared_kv_pool():
    profile = yaml.safe_load(
        (REPO_ROOT / "roles/llm_gpu_serving/defaults/main/10-profiles.yml").read_text(
            encoding="utf-8"
        )
    )["llm_profiles"]["qwen4-35b-a3b-ud-q6-k-xl"]

    assert profile["enabled"] is True
    assert profile["engine"] == "llama_cpp"
    assert profile["max_num_seqs"] == 16
    assert profile["kv_total_tokens"] == 1_523_712
    assert profile["kv_total_tokens"] < profile["max_model_len"] * profile["max_num_seqs"]


def test_sweep_artifact_sizes_match_the_hugging_face_reads():
    artifacts = [
        artifact
        for artifact in _artifacts()
        if artifact["artifact_id"] in {
            "qwen36-35b-a3b-nvfp4",
            "nemotron-super-120b-a12b-nvfp4",
            "muse-glimmer-30b-nvfp4",
            "nemotron-lightning-30b-a3b-nvfp4",
            "flash-next-nvfp4-nvidia",
        }
    ]
    by_id = {artifact["artifact_id"]: artifact for artifact in artifacts}
    assert {
        artifact_id: by_id[artifact_id]["model_store_size_bytes"]
        for artifact_id in (
            "qwen36-35b-a3b-nvfp4",
            "nemotron-super-120b-a12b-nvfp4",
            "muse-glimmer-30b-nvfp4",
            "nemotron-lightning-30b-a3b-nvfp4",
            "flash-next-nvfp4-nvidia",
        )
    } == {
        "qwen36-35b-a3b-nvfp4": 23462477857,
        "nemotron-super-120b-a12b-nvfp4": 80365684262,
        "muse-glimmer-30b-nvfp4": 24698226650,
        "nemotron-lightning-30b-a3b-nvfp4": 21583785438,
        "flash-next-nvfp4-nvidia": 132734506847,
    }


def test_flash_next_vllm_profiles_remain_disabled():
    profiles = _profiles()
    backups = [profile for name, profile in profiles.items() if name.startswith("flash-next-")]
    assert backups
    assert all(profile["enabled"] is False for profile in backups)
