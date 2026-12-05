"""Check requested speculative, context, and sampling profile dimensions."""

from pathlib import Path

import yaml

from test_engine_profiles import _artifacts, _vllm_profiles

ROOT = Path(__file__).resolve().parents[2]
VLLM_PROFILES = _vllm_profiles()
GPU_MATRIX = yaml.safe_load((ROOT / "llm-models.d/62-gpu-matrix.yml").read_text())[
    "_llm_registry_gpu_matrix"
]


def test_flash_next_profiles_are_disabled_and_unrouted():
    backups = {
        name: profile
        for name, profile in VLLM_PROFILES.items()
        if name.startswith("flash-next-")
    }

    assert backups
    assert all(profile["enabled"] is False for profile in backups.values())
    assert all(entry["artifact_id"] not in {"flash-next-unsloth-gguf", "flash-next-nvfp4-radixark"}
               for entry in GPU_MATRIX)


def test_vllm_candidate_context_and_parser_defaults():
    qwen36 = VLLM_PROFILES["qwen36-35b-a3b"]
    lightning = VLLM_PROFILES["nemotron-lightning-256k-8-fp8"]
    super_vl = VLLM_PROFILES["nemotron-super-vl-64k-8"]

    assert (qwen36["max_model_len"], qwen36["max_num_seqs"]) == (32768, 4)
    assert qwen36["kv_cache_dtype"] == "auto"
    assert (lightning["max_model_len"], lightning["max_num_seqs"]) == (200000, 8)
    assert lightning["reasoning_parser"] == "nemotron_v3"
    assert lightning["sampling_params"] == {"temperature": 1.0, "top_p": 0.95}
    assert (super_vl["max_model_len"], super_vl["max_num_seqs"]) == (65536, 8)
    assert super_vl["minimum_engine_version"] == "0.32.0"



def test_matrix_profiles_stay_within_the_registered_artifact_context():
    artifacts = {artifact["artifact_id"]: artifact for artifact in _artifacts()}
    llama_profiles = yaml.safe_load(
        (ROOT / "roles/llamacpp_serving/defaults/main/10-profiles.yml").read_text()
    )["llamacpp_serving_profiles"]
    legacy_profiles = yaml.safe_load(
        (ROOT / "roles/llm_gpu_serving/defaults/main/10-profiles.yml").read_text()
    )["llm_profiles"]

    for entry in GPU_MATRIX:
        artifact = artifacts[entry["artifact_id"]]
        if "catalog_profile" in entry:
            assert legacy_profiles[entry["profile"]]["max_model_len"] <= artifact["context_window_tokens"]
        else:
            assert entry["context_window"] + entry["max_output_tokens"] <= artifact["context_window_tokens"]
        for profiles in (VLLM_PROFILES, llama_profiles, legacy_profiles):
            if entry["profile"] in profiles:
                assert profiles[entry["profile"]]["max_model_len"] <= artifact["context_window_tokens"]


def test_radixark_flash_next_artifact_is_pinned_for_sglang_without_a_route():
    artifact = next(
        artifact
        for artifact in _artifacts()
        if artifact["artifact_id"] == "flash-next-nvfp4-radixark"
    )

    assert artifact["revision"] == "7b719225242aacd3dbd3f9407468c2ee9a9d2594"
    assert artifact["engines"] == ["sglang"]
    assert artifact["use"] == "benchmark-only"
    assert "serving_profile" not in artifact
    assert all(profile["artifact_id"] != artifact["artifact_id"] for profile in GPU_MATRIX)
