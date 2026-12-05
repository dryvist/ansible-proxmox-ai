"""Check that optional vLLM runtime settings render as their CLI flags."""

from __future__ import annotations

import json

from test_engine_profiles import _exec_start, _profiles, _render


def test_vllm_profiles_render_optional_runtime_flags():
    for name, profile in _profiles().items():
        if profile["engine"] != "vllm" or not profile.get("enabled", True):
            continue
        exec_start = _exec_start(_render(name, profile))
        if "quantization" in profile:
            assert f"--quantization {profile['quantization']}" in exec_start
        if "speculative_config" in profile:
            rendered = json.loads(exec_start.split("--speculative-config '", 1)[1].split("'", 1)[0])
            assert all(rendered.get(key) == value for key, value in profile["speculative_config"].items())
        if "engram_config" in profile:
            assert f"--engram-config '{json.dumps(profile['engram_config'])}'" in exec_start
        if profile.get("enable_flashinfer_autotune") is False:
            assert "--no-enable-flashinfer-autotune" in exec_start


def test_qwen36_vllm_profile_renders_capacity_arguments():
    profile = _profiles()["qwen36-35b-a3b"]
    exec_start = _exec_start(_render("qwen36-35b-a3b", profile))

    assert "--scheduling-policy priority" in exec_start
    assert "--max-model-len 32768" in exec_start
    assert "--max-num-seqs 4" in exec_start
    assert "--gpu-memory-utilization 0.85" in exec_start
    assert "--kv-cache-dtype auto" in exec_start
    assert "--quantization" not in exec_start
