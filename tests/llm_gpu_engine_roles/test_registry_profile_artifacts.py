"""Validate artifact registration as the source for GPU profile metadata."""

import re

import yaml

from test_engine_profiles import (
    LEGACY_ROOT,
    _artifacts,
    _catalog_model,
    _exec_start,
    _registry_entries,
    _registry_profiles,
)
from test_legacy_vllm_sweep_profiles import _render_legacy
from test_sglang_profiles import _all_profiles


def test_artifact_registry_is_the_only_source_for_model_files_and_quantization():
    artifacts = _artifacts()
    artifact_ids = [artifact["artifact_id"] for artifact in artifacts]
    assert len(artifact_ids) == len(set(artifact_ids))

    required = {
        "artifact_id",
        "hf_repo",
        "include_globs",
        "format",
        "quantization",
        "engines",
        "use",
    }
    assert all(required <= artifact.keys() for artifact in artifacts)
    assert all(artifact["include_globs"] for artifact in artifacts)
    assert all(artifact["use"] in {"serving", "benchmark-only"} for artifact in artifacts)

    campaign_artifacts = [artifact for artifact in artifacts if "model_size" in artifact]
    assert all(artifact["model_task"] for artifact in campaign_artifacts)
    assert all(artifact["model_task_source"] in {"model_card", "inferred"} for artifact in campaign_artifacts)
    assert all("model_task" not in artifact or "model_task_source" in artifact for artifact in artifacts)

    registry_entries = _registry_entries()
    assert all("artifact_id" in entry for entry in registry_entries)
    assert all(
        not {"hf_repo", "include_globs", "format", "quantization"} & entry.keys()
        for entry in registry_entries
    )
    assert all(
        not {"quant", "gguf_file"} & profile.keys() for profile in _all_profiles().values()
    )

    profiles = _registry_profiles()
    assert profiles["small"]["artifact_id"] == "qwen35-9b-q4-k-m"
    assert all(
        model["artifact"]["use"] == "serving"
        for name, model in profiles.items()
        if name != "max"
    )
    assert profiles["max"]["client_model_id"] == "gpu-max"
    assert profiles["max"]["enabled"] is False
    assert profiles["max"]["servable"] is False
    assert profiles["max"]["artifact"]["use"] == "benchmark-only"
    assert profiles["small"]["artifact"]["engines"] == ["llama_cpp"]
    primary = profiles["qwen4-35b-a3b-ud-q6-k-xl"]
    assert primary["artifact_id"] == "qwen4-35b-a3b-ud-q6-k-xl"
    assert primary["artifact"]["format"] == "GGUF"


def test_flash_next_backup_artifact_has_no_serving_profile():
    defaults = yaml.safe_load(
        (LEGACY_ROOT / "defaults/main/10-profiles.yml").read_text(encoding="utf-8")
    )
    profile_name = "flash-next-small-128k-8"
    profile = defaults["llm_profiles"][profile_name]
    artifact = next(
        artifact
        for artifact in _artifacts()
        if artifact["artifact_id"] == "flash-next-unsloth-gguf"
    )

    assert profile["enabled"] is False
    assert profile_name not in _registry_profiles()
    assert "serving_profile" not in artifact
    assert artifact["use"] == "benchmark-only"
    gpu_max = _registry_profiles()["max"]
    assert gpu_max["client_model_id"] == "gpu-max"
    assert gpu_max["enabled"] is False
    assert gpu_max["servable"] is False
    assert gpu_max["artifact"]["artifact_id"] == "flash-next-iq3-s"
    assert "serving_profile" not in gpu_max["artifact"]
    assert re.fullmatch(r"[0-9a-f]{40}", artifact["revision"])


def test_best_liked_mid_flash_next_quant_is_revision_pinned():
    artifact = next(
        artifact
        for artifact in _artifacts()
        if artifact["artifact_id"] == "flash-next-unsloth-ud-q3-k-xl"
    )

    assert artifact["quantization"] == "UD-Q3_K_XL"
    assert artifact["include_globs"] == ["UD-Q3_K_XL/*"]
    assert re.fullmatch(r"[0-9a-f]{40}", artifact["revision"])
    assert artifact["use"] == "benchmark-only"


def test_qwen4_gguf_quants_and_embedded_mtp_head_are_pinned_with_q6_serving():
    artifacts = {artifact["artifact_id"]: artifact for artifact in _artifacts()}
    quantizations = {
        "qwen4-35b-a3b-ud-q3-k-xl": ("UD-Q3_K_XL", ["UD-Q3_K_XL/*"]),
        "qwen4-35b-a3b-ud-q4-k-xl": ("UD-Q4_K_XL", ["UD-Q4_K_XL/*"]),
        "qwen4-35b-a3b-ud-q5-k-xl": ("UD-Q5_K_XL", ["UD-Q5_K_XL/*"]),
        "qwen4-35b-a3b-ud-q6-k-xl": (
            "UD-Q6_K_XL",
            ["UD-Q6_K_XL/*", "mmproj-F16.gguf"],
        ),
        "qwen4-35b-a3b-q8-0": ("Q8_0", ["Q8_0/*"]),
    }
    revision = "85a51187d937d87d799be9a10fa30732ee31432c"

    for artifact_id, (quantization, include_globs) in quantizations.items():
        artifact = artifacts[artifact_id]
        assert artifact["revision"] == revision
        assert artifact["include_globs"] == include_globs
        assert artifact["format"] == "GGUF"
        assert artifact["quantization"] == quantization
        assert artifact["engines"] == ["llama_cpp"]
        assert artifact["use"] == (
            "serving" if artifact_id == "qwen4-35b-a3b-ud-q6-k-xl" else "benchmark-only"
        )

    q6 = artifacts["qwen4-35b-a3b-ud-q6-k-xl"]
    assert q6["model_store_size_bytes"] == 52211487008
    assert q6["gpu_resident_size_bytes"] == 30450999392
    assert q6["gguf_file"] == "UD-Q6_K_XL/Qwen4-35B-A3B-UD-Q6_K_XL-00001-of-00002.gguf"
    assert q6["mmproj_file"] == "mmproj-F16.gguf"
    assert q6["required_artifact_ids"] == ["qwen4-35b-a3b-mmproj-f16"]

    assert "qwen4-35b-a3b-mtp-q8-0" not in artifacts
    qwen4_artifacts = {
        artifact_id: artifact
        for artifact_id, artifact in artifacts.items()
        if artifact_id.startswith("qwen4-35b-a3b-")
    }
    assert all(
        "MTP/mtp-" not in selector
        for artifact in qwen4_artifacts.values()
        for selector in artifact.get("include_globs", [])
    )
    sidecars = ["qwen4-35b-a3b-mmproj-f16"]
    assert len({artifacts[a]["hf_repo"] for a in [*quantizations, *sidecars]}) == 1
    assert artifacts["qwen4-35b-a3b-ud-q4-k-xl"]["required_artifact_ids"] == [
        "qwen4-35b-a3b-mmproj-f16"
    ]
    assert artifacts["qwen4-35b-a3b-mmproj-f16"]["include_globs"] == ["mmproj-F16.gguf"]


def test_qwen4_medium_profile_uses_no_mmap_for_the_cpu_ram_ngram_table():
    profiles = yaml.safe_load(
        (LEGACY_ROOT / "defaults/main/10-profiles.yml").read_text(encoding="utf-8")
    )["llm_profiles"]
    profile = profiles["qwen4-35b-a3b-ud-q6-k-xl"]
    registered = _registry_profiles()["qwen4-35b-a3b-ud-q6-k-xl"]
    catalog_model = _catalog_model(registered["client_model_id"])
    assert profile["engine"] == "llama_cpp"
    assert profile["max_model_len"] == catalog_model["context_window"]
    assert profile["max_num_seqs"] == catalog_model["max_parallel_requests"]
    assert profile["kv_total_tokens"] == 1523712
    assert profile["flash_attention"] is True
    assert profile["gpu_layers"] == 99
    assert profile["kv_cache_dtype"] == "q8_0"
    assert profile["llamacpp_cache_ram_mib"] == 8192
    assert profile["extra_args"] == [
        "--load-mode",
        "none",
        "-ot",
        "per_layer_token_embd=CPU",
        "--kv-unified",
        "--ctx-checkpoints",
        "32",
        "--spec-type",
        "draft-mtp",
        "--spec-draft-n-max",
        "2",
        "-ctkd",
        "q8_0",
        "-ctvd",
        "q8_0",
    ]
    rendered = " ".join(
        _exec_start(_render_legacy("qwen4-35b-a3b-ud-q6-k-xl", profile)).split()
    )
    assert f"--kv-unified-per-slot {profile['max_model_len']}" in rendered
    assert profile["floor"] == {
        "concurrency": 1,
        "input_len": 4096,
        "output_len": 128,
        "min_tok_s_per_agent": 150,
        "max_ttft_p90_ms": 2500,
        "evidence": (
            "2026-12-04 llama-bench b12969, RTX PRO 6000, UD-Q6_K_XL, -ngl 99 -fa 1 -lm none, "
            "2 passes x 3 repeats: pp4096 2070-2366 t/s, tg128 173-176 t/s "
            "(dryvist/ansible-proxmox-ai#3146); TTFT bound derived from pp4096; replaced by suite results"
        ),
    }
