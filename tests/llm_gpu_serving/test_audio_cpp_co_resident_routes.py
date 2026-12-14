"""Rendered audio.cpp configuration for co-resident speech routes."""

from __future__ import annotations

import json

import jinja2
from ansible.plugins.filter.core import FilterModule

from test_audio_cpp_profile import REPO_ROOT, _artifacts, _loaded_profiles, _load, _registry_entries


def _audio_config(registry_model: dict, port: int = 8081) -> dict:
    env = jinja2.Environment()
    env.filters.update(FilterModule().filters())
    template = (REPO_ROOT / "roles/llm_gpu_serving/templates/audio-cpp-server.json.j2").read_text(encoding="utf-8")
    return json.loads(
        env.from_string(template).render(
            llm_gpu_serving_listen_host="gpu-guest",
            ansible_facts={"default_ipv4": {"address": "gpu-guest"}},
            llm_gpu_serving_profile={"port": port},
            llm_gpu_serving_audio_cpp_backend="vulkan",
            llm_gpu_serving_audio_cpp_threads=4,
            llm_gpu_serving_profile_registry_model=registry_model,
        )
    )


def test_speech_profile_aggregates_the_two_pinned_audio_cpp_models():
    host = _load("inventory/host_vars/llm-ada-lovelace-6X-16GB-embed.yml")
    profile = _loaded_profiles({})["speech"]
    models = profile["audio_cpp_models"]
    speech_record = next(item for item in _registry_entries() if item["profile"] == "speech")
    artifacts_by_id = {item["artifact_id"]: item for item in _artifacts()}
    expected_model_ids = {
        artifacts_by_id[route["artifact_id"]]["hf_repo"]
        for route in [speech_record, *speech_record.get("co_resident_routes", [])]
    }

    assert host["llm_gpu_serving_co_resident_profiles"] == ["speech"]
    assert profile["engine"] == "audio_cpp"
    assert {model["id"] for model in models} == expected_model_ids
    assert {model["family"] for model in models} == {"qwen3_asr", "ming3_tts"}
    assert {model["task"] for model in models} == {"asr", "tts"}
    assert {model["path"] for model in models} == {
        "/var/lib/llm/models/audio-cpp/audio.cpp-gguf/Qwen3-ASR-1.7B-GGUF/qwen3-asr-1.7b-q8_0.gguf",
        "/var/lib/llm/models/audio-cpp/Ming-3.0-TTS-0.5B-GGUF/ming-3.0-tts-0.5b-q8_0.gguf",
    }
    artifacts = {item["artifact_id"]: item for item in _artifacts()}
    assert artifacts["qwen3-asr-1-7b-q8-0"]["sha256"] == "3bc2462eca3a3a8f56abcd860d0943ffdc0546547dde55a9d08589607d6f3936"
    assert artifacts["qwen3-asr-1-7b-q8-0"]["model_store_size_bytes"] == 2473017600
    assert artifacts["qwen3-asr-1-7b-q8-0"]["required_artifact_ids"] == ["ming-3-0-tts-0-5b-q8-0"]
    assert artifacts["ming-3-0-tts-0-5b-q8-0"]["sha256"] == "fcf2aa25e8e9cf2065a936e506581735c64d6255fb7869f09fbb61a2dde09aa1"
    assert artifacts["ming-3-0-tts-0-5b-q8-0"]["model_store_size_bytes"] == 1742280896


def test_host_route_override_switches_a_co_resident_route_off():
    host = _load("inventory/host_vars/llm-ada-lovelace-6X-16GB-embed.yml")
    overrides = host.get("llm_gpu_serving_co_resident_route_overrides", {})
    speech_record = next(item for item in _registry_entries() if item["profile"] == "speech")
    routes = speech_record.get("co_resident_routes", [])
    speech_overrides = overrides.get("speech", {})
    disabled = {
        route["client_model_id"]
        for route in routes
        if not speech_overrides.get(route["client_model_id"], {}).get("enabled", True)
    }
    assert disabled, "the embed host must switch off a declared co-resident route"

    artifacts_by_id = {item["artifact_id"]: item for item in _artifacts()}
    declared_routes = [speech_record, *routes]
    declared_ids = {artifacts_by_id[route["artifact_id"]]["hf_repo"] for route in declared_routes}
    disabled_ids = {
        artifacts_by_id[route["artifact_id"]]["hf_repo"]
        for route in routes
        if route["client_model_id"] in disabled
    }
    assert len(disabled_ids) == 1

    profile = _loaded_profiles()["speech"]
    models = profile["audio_cpp_models"]
    config = _audio_config(profile)
    assert {model["id"] for model in models} == declared_ids - disabled_ids
    assert config["max_loaded_models"] == len(models) == len(declared_ids) - 1
    assert {model["task"] for model in config["models"]} == {"asr"}
    assert {model["id"] for model in config["models"]} == declared_ids - disabled_ids


def test_audio_config_without_route_overrides_is_unchanged():
    profile = _loaded_profiles({})["speech"]
    config = _audio_config(profile)

    assert config["max_loaded_models"] == len(profile["audio_cpp_models"]) == 2
    assert {model["task"] for model in config["models"]} == {"asr", "tts"}
