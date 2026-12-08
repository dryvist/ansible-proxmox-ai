"""Validate the Pro6000 tier's registry-owned profile contract."""

from pathlib import Path

import yaml

from _gpu_registry_small_alternatives import assert_small_alternatives
from test_gpu_model_info_profile import _projected_entries


REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTRY_FILES = (
    REPO_ROOT / "llm-models.d/60-gpu.yml",
    REPO_ROOT / "llm-models.d/61-gpu-sweeps.yml",
    REPO_ROOT / "llm-models.d/62-gpu-matrix.yml",
)
ARTIFACT_FILES = tuple(sorted((REPO_ROOT / "llm-models.d").glob("*artifacts*.yml")))
REGISTRY_DEFAULTS = REPO_ROOT / "roles/llm_router/defaults/main/20-registry.yml"
REGISTRY_TASKS = REPO_ROOT / "roles/llm_router/tasks/registry.yml"
VLLM_DEFAULTS = REPO_ROOT / "roles/vllm_serving/defaults/main/10-profiles.yml"
LLAMACPP_DEFAULTS = REPO_ROOT / "roles/llamacpp_serving/defaults/main/10-profiles.yml"
SGLANG_DEFAULTS = REPO_ROOT / "roles/sglang_serving/defaults/main/10-profiles.yml"
VLLM_CONTAINER_DEFAULTS = REPO_ROOT / "roles/vllm_container_serving/defaults/main/10-profiles.yml"
VLLM_CORE_DEFAULTS = REPO_ROOT / "roles/vllm_serving/defaults/main/00-engine.yml"


def _entries() -> list[dict]:
    return [
        entry
        for path in REGISTRY_FILES
        for key, values in yaml.safe_load(path.read_text(encoding="utf-8")).items()
        if key.startswith("_llm_registry_gpu")
        for entry in values
    ]


GPU_CORE_DEFAULTS = REPO_ROOT / "roles/llm_gpu_serving/defaults/main/00-core.yml"
LEGACY_DEFAULTS = REPO_ROOT / "roles/llm_gpu_serving/defaults/main/10-profiles.yml"


def _serving_profiles() -> dict:
    vllm_core = yaml.safe_load(VLLM_DEFAULTS.read_text(encoding="utf-8"))[
        "vllm_serving_profiles_core"
    ]
    vllm_families = yaml.safe_load(
        VLLM_DEFAULTS.with_name("11-profile-families.yml").read_text(encoding="utf-8")
    )["vllm_serving_profiles_specialized"]
    vllm = {**vllm_core, **vllm_families}
    llamacpp = yaml.safe_load(LLAMACPP_DEFAULTS.read_text(encoding="utf-8"))["llamacpp_serving_profiles"]
    sglang = yaml.safe_load(SGLANG_DEFAULTS.read_text(encoding="utf-8"))["sglang_serving_profiles"]
    vllm_container_core = yaml.safe_load(VLLM_CONTAINER_DEFAULTS.read_text(encoding="utf-8"))[
        "vllm_container_serving_profiles_core"
    ]
    vllm_container_families = yaml.safe_load(
        VLLM_CONTAINER_DEFAULTS.with_name("11-profile-families.yml").read_text(encoding="utf-8")
    )["vllm_container_serving_profiles_specialized"]
    vllm_container = {**vllm_container_core, **vllm_container_families}
    legacy = yaml.safe_load(LEGACY_DEFAULTS.read_text(encoding="utf-8"))["llm_profiles"]
    return {**legacy, **vllm, **llamacpp, **sglang, **vllm_container}


def test_pro6000_profiles_are_guarded_and_free(llm_model_catalog: list[dict]) -> None:
    entries = _entries()
    artifacts = [
        artifact
        for path in ARTIFACT_FILES
        for key, values in yaml.safe_load(path.read_text(encoding="utf-8")).items()
        if key.startswith("_llm_model_artifacts") or key.endswith("_artifacts")
        for artifact in values
    ]
    artifacts_by_id = {artifact["artifact_id"]: artifact for artifact in artifacts}
    defaults = yaml.safe_load(REGISTRY_DEFAULTS.read_text(encoding="utf-8"))
    serving_profiles = _serving_profiles()
    serving_core = yaml.safe_load(VLLM_CORE_DEFAULTS.read_text(encoding="utf-8"))
    gpu_core = yaml.safe_load(GPU_CORE_DEFAULTS.read_text(encoding="utf-8"))

    profiles = [entry["profile"] for entry in entries]
    assert profiles
    assert len(profiles) == len(set(profiles))
    assert set(profiles) <= set(serving_profiles)
    assert defaults["llm_router_gpu_profiles_enabled"] is False
    # Profiles a serving role keeps declared after the registry retired them
    # stay disabled; the retired set itself is whatever the registry no
    # longer references.
    fallback_profile = "qwen4-35b-a3b-ud-q6-k-xl"
    retired = set(serving_profiles) - set(profiles) - {fallback_profile}
    assert retired
    assert all(not serving_profiles[name]["enabled"] for name in retired)
    assert serving_profiles[fallback_profile]["enabled"] is True
    assert serving_profiles[fallback_profile]["engine"] == "llama_cpp"
    assert len({entry["client_model_id"] for entry in entries}) == len(entries)
    assert all(entry["artifact_id"] in artifacts_by_id for entry in entries)
    assert len(artifacts_by_id) == len(artifacts)
    assert all("upstream_model_id" not in entry for entry in entries)
    qwen4_entries = [entry for entry in entries if entry["profile"] == "qwen4-35b-a3b-fp8-vllm-container"]
    assert len(qwen4_entries) == 1
    assert [entry["profile"] for entry in entries if entry.get("servable") is True] == [
        "qwen4-35b-a3b-fp8-vllm-container"
    ]
    qwen4 = qwen4_entries[0]
    qwen4_projected = next(
        entry
        for entry in _projected_entries()
        if entry["client_model_id"] == qwen4["client_model_id"]
    )
    qwen4_catalog_model = next(
        model
        for model in llm_model_catalog
        if model["name"] == qwen4_projected["catalog_model_name"]
    )
    qwen4_catalog_profile = qwen4_catalog_model.get("profiles", {}).get(
        qwen4_projected.get("catalog_profile_name", ""), {}
    )
    qwen4_catalog_window = qwen4_catalog_profile.get(
        "context_window", qwen4_catalog_model["context_window"]
    )
    qwen4_catalog_parallel_requests = qwen4_catalog_profile.get(
        "max_parallel_requests", qwen4_catalog_model["max_parallel_requests"]
    )
    assert qwen4["client_model_id"] == qwen4["profile"].removesuffix("-fp8-vllm-container")
    assert qwen4["artifact_id"] == "qwen4-35b-a3b-fp8-vllm-container"
    assert qwen4["enabled"] is True
    assert qwen4["route_group"] == "medium"
    assert qwen4_projected["context_window"] + qwen4_projected["max_output_tokens"] == serving_profiles[
        qwen4["profile"]
    ]["max_model_len"]
    assert "max_parallel_requests" not in qwen4
    assert qwen4["catalog_limit_overrides"] == ["context_window"]
    assert qwen4_projected["max_parallel_source"] == "catalog"
    assert qwen4_projected["max_parallel_requests"] == qwen4_catalog_parallel_requests
    assert serving_profiles[qwen4["profile"]]["max_num_seqs"] == 16
    assert qwen4_projected["execution_width"] == 16
    assert qwen4_projected["admitted_waiters"] == (
        qwen4_catalog_parallel_requests - qwen4_projected["execution_width"]
    )
    assert qwen4.get("stable_aliases", []) == []
    studio_entries = yaml.safe_load(
        (REPO_ROOT / "llm-models.d/10-large.yml").read_text(encoding="utf-8")
    )["_llm_registry_large"]
    studio_primary = next(
        entry for entry in studio_entries if entry.get("serving_role") == "primary"
    )
    assert studio_primary["route_group"] == "medium"
    assert studio_primary["stable_aliases"] == [
        "subagent",
        "review-oss",
        "review-private",
        "review-local",
        "hermes-default",
        "default",
        "auto",
        "coding",
        "gate-review",
        "standard",
        "security-review",
        "critical",
        "long",
        "best",
    ]

    small = next(entry for entry in entries if entry["profile"] == "small")
    small_artifact = artifacts_by_id[small["artifact_id"]]
    assert small["artifact_id"] == "qwen35-9b-q4-k-m"
    assert small["enabled"] is False
    assert small["servable"] is False
    assert small["context_window"] == 6144
    assert small["max_output_tokens"] == 2048
    assert serving_profiles["small"]["engine"] == "llama_cpp"
    assert serving_profiles["small"]["max_model_len"] == 8192
    assert small_artifact["format"] == "GGUF"
    assert small_artifact["engines"] == ["llama_cpp"]
    assert small_artifact["gguf_file"] == "Qwen3.5-9B-Q4_K_M.gguf"

    co_resident = next(entry for entry in entries if entry["profile"] == "small-c4-64k")
    co_resident_profile = serving_profiles["small-c4-64k"]
    assert co_resident["artifact_id"] == small["artifact_id"]
    assert co_resident["route_group"] == "small"
    assert co_resident["order"] == 2
    assert co_resident["max_parallel_requests"] == 4
    assert co_resident["context_window"] == 32768
    assert co_resident["max_output_tokens"] == 32768
    assert co_resident["context_window"] + co_resident["max_output_tokens"] == 65536
    assert co_resident_profile["engine"] == "llama_cpp"
    assert co_resident_profile["max_model_len"] == 65536
    assert co_resident_profile["max_num_seqs"] == 4
    assert co_resident_profile["kv_cache_dtype"] == "q8_0"
    assert co_resident_profile["gpu_memory_reserve_gib"] == 20

    assert_small_alternatives(
        entries,
        artifacts_by_id,
        serving_profiles,
        co_resident_profile,
    )

    for entry in entries:
        assert entry["provider"] == "hosted_vllm"
        assert entry["tier"] == "gpu"
        if entry["profile"] == qwen4["profile"]:
            assert entry["servable"] is True
            assert serving_profiles[entry["profile"]]["max_num_seqs"] == 16
            assert serving_profiles[entry["profile"]]["floor"]["concurrency"] == 1
            continue
        assert entry["servable"] is False
        if entry["enabled"]:
            assert entry["lifecycle"] == "current"
            assert entry["catalog_profile"] == entry["profile"]
            assert all(
                arm in entry["notes"]
                for arm in (
                    'OFF {"enable_thinking":false}',
                    'default {"enable_thinking":true}',
                    'medium {"enable_thinking":true,"medium_effort":true}',
                )
            )
            continue
        if "catalog_profile" in entry and "context_window" not in entry:
            assert entry["catalog_profile"] == entry["profile"]
            assert entry["num_retries"] == 0
            continue
        assert isinstance(entry["context_window"], int) and entry["context_window"] > 0
        assert isinstance(entry["max_output_tokens"], int) and entry["max_output_tokens"] > 0
        assert entry.get("input_cost_per_token", 0) == 0
        assert entry.get("output_cost_per_token", 0) == 0
        assert isinstance(entry["max_parallel_requests"], int) and entry["max_parallel_requests"] > 0
        assert entry["num_retries"] == 0

    assert serving_profiles[fallback_profile]["floor"]["concurrency"] == 1

    benchmark_only_entry = next(entry for entry in entries if entry["profile"] == "max")
    assert benchmark_only_entry["enabled"] is False
    assert benchmark_only_entry["servable"] is False
    assert artifacts_by_id[benchmark_only_entry["artifact_id"]]["use"] == "benchmark-only"
    assert all(
        artifacts_by_id[entry["artifact_id"]]["use"] == "serving"
        for entry in entries
        if entry is not benchmark_only_entry
    )
    for entry in entries:
        projected_entry = (
            qwen4_projected
            if entry["profile"] == qwen4["profile"]
            else entry
        )
        model_window = (
            qwen4_catalog_window
            if entry["profile"] == qwen4["profile"]
            else artifacts_by_id[entry["artifact_id"]].get("context_window_tokens")
        )
        if model_window is not None:
            if "catalog_profile" in entry:
                assert serving_profiles[entry["profile"]]["max_model_len"] <= model_window
            else:
                assert (
                    projected_entry["context_window"]
                    + projected_entry["max_output_tokens"]
                    <= model_window
                )

    assert serving_core["vllm_serving_version"] == gpu_core["llm_gpu_serving_vllm_version"]
    assert serving_core["vllm_serving_b12x_version"] == gpu_core["llm_gpu_serving_b12x_version"]

    for entry in entries:
        profile = serving_profiles[entry["profile"]]
        projected_entry = (
            qwen4_projected
            if entry["profile"] == qwen4["profile"]
            else entry
        )
        model_window = (
            qwen4_catalog_window
            if entry["profile"] == qwen4["profile"]
            else artifacts_by_id[entry["artifact_id"]].get("context_window_tokens")
        )
        if "catalog_profile" in entry:
            if model_window is not None:
                assert profile["max_model_len"] <= model_window
        else:
            assert (
                projected_entry["context_window"]
                + projected_entry["max_output_tokens"]
                <= profile["max_model_len"]
            )
