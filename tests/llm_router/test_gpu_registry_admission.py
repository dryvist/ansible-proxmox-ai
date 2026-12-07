"""Validate GPU router admission caps against serving profile slots."""

from test_gpu_model_info_profile import _projected_entries
from test_gpu_registry import _entries, _serving_profiles


def test_router_admission_supports_load_sweep_and_engine_slots(llm_model_catalog: list[dict]) -> None:
    """Catalog admission caps are independent of the medium engine's slots."""
    entries = _entries()
    serving_profiles = _serving_profiles()
    medium_profile = "qwen4-35b-a3b-fp8-vllm-container"
    medium = next(entry for entry in _projected_entries() if entry.get("profile") == medium_profile)
    catalog_model = next(
        model for model in llm_model_catalog if model["name"] == medium["catalog_model_name"]
    )
    catalog_profile = catalog_model.get("profiles", {}).get(
        medium.get("catalog_profile_name", ""), {}
    )
    catalog_cap = catalog_profile.get(
        "max_parallel_requests", catalog_model["max_parallel_requests"]
    )
    admission_profiles = {
        entry["profile"]
        for entry in entries
        if entry["client_model_id"].startswith("gpu-sweep-")
    }

    caps = {
        entry["profile"]: entry.get(
            "max_parallel_requests",
            64 if entry["profile"] in admission_profiles
            else serving_profiles[entry["profile"]]["max_num_seqs"],
        )
        for entry in entries
    }
    caps[medium_profile] = medium["max_parallel_requests"]
    expected_caps = {
        name: 64 if name in admission_profiles else serving_profiles[name]["max_num_seqs"]
        for name in caps
    }
    expected_caps[medium_profile] = catalog_cap
    assert caps == expected_caps

    assert medium["max_parallel_source"] == "catalog"
    assert caps[medium_profile] == catalog_cap
    assert serving_profiles[medium_profile]["max_num_seqs"] == 16
    assert medium["execution_width"] == 16
