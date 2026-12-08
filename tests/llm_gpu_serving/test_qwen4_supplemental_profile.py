"""The retained Qwen4 GGUF artifact keeps its own serving profile beside the vLLM container."""

from __future__ import annotations

import ast

from test_audio_cpp_profile import _artifacts, _jinja, _load, _registry_entries


def test_qwen4_supplemental_gguf_keeps_its_legacy_serving_profile():
    tasks = _load("roles/llm_gpu_serving/tasks/load-registry.yml")
    index = next(
        task
        for task in tasks
        if task.get("name") == "Index supplemental profiles declared by serving artifacts"
    )
    profile_name = "qwen4-35b-a3b-ud-q6-k-xl"
    profile = _load("roles/llm_gpu_serving/defaults/main/10-profiles.yml")["llm_profiles"][profile_name]
    container_entry = next(
        entry
        for entry in _registry_entries()
        if entry["profile"] == "qwen4-35b-a3b-fp8-vllm-container"
    )
    artifacts = _artifacts()
    artifacts_by_id = {artifact["artifact_id"]: artifact for artifact in artifacts}
    result = _jinja().from_string(
        index["ansible.builtin.set_fact"]["llm_gpu_serving_registry_by_profile"]
    ).render(
        llm_gpu_serving_registry_by_profile={},
        llm_gpu_serving_registry_profiles=[container_entry],
        llm_gpu_serving_profiles={profile_name: profile},
        llm_gpu_serving_model_artifacts=artifacts,
    )
    resolved = ast.literal_eval(result)

    assert set(resolved) == {profile_name}
    fallback = resolved[profile_name]
    assert fallback["artifact_id"] == "qwen4-35b-a3b-ud-q6-k-xl"
    assert fallback["artifact"]["serving_profile"] == profile_name
    assert fallback["artifact"]["use"] == "serving"
    assert profile["engine"] in fallback["artifact"]["engines"]
    assert "qwen4-35b-a3b-fp8-vllm-container" not in resolved
