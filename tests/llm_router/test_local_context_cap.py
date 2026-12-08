"""Local registry limits fit their engines and the total context cap."""

import yaml

from test_gpu_model_info_profile import _projected_entries
from test_gpu_registry import (
    LEGACY_DEFAULTS,
    LLAMACPP_DEFAULTS,
    REPO_ROOT,
    SGLANG_DEFAULTS,
    VLLM_CONTAINER_DEFAULTS,
    VLLM_DEFAULTS,
    ARTIFACT_FILES,
    _serving_profiles,
)


MAX_LOCAL_CONTEXT_TOKENS = 200000


def test_local_registry_and_serving_profiles_fit_the_total_context_cap(
    llm_model_catalog: list[dict],
):
    local_tiers = yaml.safe_load(
        (REPO_ROOT / "roles/llm_router/defaults/main/59-key-scopes.yml").read_text(
            encoding="utf-8"
        )
    )["llm_router_local_registry_tiers"]
    profile_sources = (
        (VLLM_DEFAULTS, "vllm_serving_profiles_core"),
        (
            VLLM_DEFAULTS.with_name("11-profile-families.yml"),
            "vllm_serving_profiles_specialized",
        ),
        (LLAMACPP_DEFAULTS, "llamacpp_serving_profiles"),
        (SGLANG_DEFAULTS, "sglang_serving_profiles"),
        (VLLM_CONTAINER_DEFAULTS, "vllm_container_serving_profiles_core"),
        (LEGACY_DEFAULTS, "llm_profiles"),
    )
    serving_profiles = _serving_profiles()
    local_entries = [entry for entry in _projected_entries() if entry["tier"] in local_tiers]
    assert local_entries
    gpu_serving_entries = [
        entry
        for entry in local_entries
        if entry["tier"] == "gpu"
        and entry.get("enabled") is True
        and entry.get("servable") is True
    ]
    assert gpu_serving_entries
    gpu_profile_context_caps = {}
    for gpu_entry in gpu_serving_entries:
        catalog_models = [
            model
            for model in llm_model_catalog
            if model.get("name") == gpu_entry["catalog_model_name"]
        ]
        assert len(catalog_models) == 1
        catalog_model = catalog_models[0]
        catalog_profile = catalog_model.get("profiles", {}).get(
            gpu_entry.get("catalog_profile_name", ""), {}
        )
        contract_context_window = catalog_profile.get(
            "context_window", catalog_model.get("context_window")
        )
        contract_parallel_requests = catalog_profile.get(
            "max_parallel_requests", catalog_model.get("max_parallel_requests")
        )
        limit_overrides = set(gpu_entry.get("catalog_limit_overrides", []))
        assert isinstance(contract_context_window, int) and contract_context_window > 0
        assert isinstance(contract_parallel_requests, int) and contract_parallel_requests > 0

        gpu_profile = serving_profiles[gpu_entry["profile"]]
        if "context_window" in limit_overrides:
            assert (
                gpu_entry["context_window"] + gpu_entry["max_output_tokens"]
                == gpu_profile["max_model_len"]
            )
        else:
            assert gpu_entry["context_window"] == (
                contract_context_window - gpu_entry["max_output_tokens"]
            )
            assert gpu_profile["max_model_len"] == contract_context_window

        if "max_parallel_requests" in limit_overrides:
            assert gpu_entry["max_parallel_requests"] == gpu_profile["max_num_seqs"]
        else:
            assert gpu_profile["max_num_seqs"] == contract_parallel_requests
        if gpu_profile["engine"] == "llama_cpp":
            assert "--kv-unified" in gpu_profile.get("extra_args", [])

        gpu_profile_context_caps[gpu_entry["profile"]] = (
            gpu_entry["context_window"] + gpu_entry["max_output_tokens"]
        )
        for path in ARTIFACT_FILES:
            artifact_groups = yaml.safe_load(path.read_text(encoding="utf-8"))
            for artifacts in artifact_groups.values():
                for artifact in artifacts:
                    if (
                        artifact.get("serving_profile")
                        and artifact.get("hf_repo") == catalog_model.get("hf_repo")
                    ):
                        gpu_profile_context_caps[artifact["serving_profile"]] = contract_context_window

    for path, key in profile_sources:
        profiles = yaml.safe_load(path.read_text(encoding="utf-8"))[key]
        assert profiles, path
        for name, profile in profiles.items():
            profile_cap = gpu_profile_context_caps.get(name, MAX_LOCAL_CONTEXT_TOKENS)
            assert 0 < profile["max_model_len"] <= profile_cap, (path, name)

    for entry in local_entries:
        engine_window = (
            serving_profiles[entry["profile"]]["max_model_len"]
            if "profile" in entry
            else MAX_LOCAL_CONTEXT_TOKENS
        )
        profile_cap = gpu_profile_context_caps.get(
            entry.get("profile", ""), MAX_LOCAL_CONTEXT_TOKENS
        )
        assert engine_window <= profile_cap, entry["client_model_id"]
        if "context_window" in entry:
            output_budget = entry.get("max_output_tokens", entry["context_window"])
            assert entry["context_window"] + output_budget <= engine_window, (
                entry["client_model_id"]
            )
