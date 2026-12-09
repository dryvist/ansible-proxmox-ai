"""Verify SGLang profiles render their registered model and runtime flags."""

from pathlib import Path

import jinja2
import yaml

from test_engine_profiles import _profiles, _registry_profiles

ROOT = Path(__file__).resolve().parents[2]
SGLANG_ROOT = ROOT / "roles/sglang_serving"
VLLM_CONTAINER_ROOT = ROOT / "roles/vllm_container_serving"
LEGACY_ROOT = ROOT / "roles/llm_gpu_serving"


def _sglang_profiles() -> dict:
    return yaml.safe_load(
        (SGLANG_ROOT / "defaults/main/10-profiles.yml").read_text(encoding="utf-8")
    )["sglang_serving_profiles"]


def _all_profiles() -> dict:
    legacy = yaml.safe_load(
        (LEGACY_ROOT / "defaults/main/10-profiles.yml").read_text(encoding="utf-8")
    )["llm_profiles"]
    vllm_container_core = yaml.safe_load(
        (VLLM_CONTAINER_ROOT / "defaults/main/10-profiles.yml").read_text(encoding="utf-8")
    )["vllm_container_serving_profiles_core"]
    vllm_container_families = yaml.safe_load(
        (VLLM_CONTAINER_ROOT / "defaults/main/11-profile-families.yml").read_text(encoding="utf-8")
    )["vllm_container_serving_profiles_specialized"]
    return {
        **_profiles(),
        **_sglang_profiles(),
        **legacy,
        **vllm_container_core,
        **vllm_container_families,
    }


def _render(profile_name: str, profile: dict) -> str:
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(SGLANG_ROOT / "templates"),
        trim_blocks=True,
        undefined=jinja2.StrictUndefined,
    )
    env.filters["comment"] = lambda text: "\n".join(
        f"# {line}" if line else "#" for line in str(text).splitlines()
    )
    model = _registry_profiles()[profile_name]
    resolved = {
        **profile,
        "port": env.from_string(str(profile["port"])).render(nvidia_gpu_guest_api_port=10434),
    }
    common = {
        "ansible_managed": "Managed by Ansible",
        "ansible_facts": {"default_ipv4": {"address": "LISTEN_ADDRESS"}},
        "nvidia_gpu_guest_user": "llm-gpu-serving",
        "nvidia_gpu_guest_group": "llm-gpu-serving",
        "nvidia_gpu_guest_data_dir": "/var/lib/llm-gpu-serving",
        "nvidia_gpu_guest_venv": "/opt/llm-gpu-serving/venv",
        "nvidia_gpu_guest_cuda_home": "/usr/local/cuda-X.Y",
        "nvidia_gpu_guest_hf_home": "HF_CACHE_HOME",
        "nvidia_gpu_guest_listen_host": "LISTEN_ADDRESS",
    }
    return env.get_template("sglang-serving.service.j2").render(
        **common,
        sglang_serving_profile_name=profile_name,
        sglang_serving_profile=resolved,
        sglang_serving_profile_registry_model=model,
        sglang_serving_profile_model_dir=f"/cache/models/{model['artifact']['hf_repo']}",
    )


def test_every_registry_profile_has_exactly_one_engine_profile():
    profiles = _all_profiles()
    registry_profiles = _registry_profiles()
    assert set(registry_profiles) <= set(profiles)
    fallback_profile = "qwen4-35b-a3b-ud-q6-k-xl"
    assert {
        name for name, profile in profiles.items() if profile.get("enabled", True)
    } - {"max", fallback_profile} <= set(registry_profiles)
    assert profiles[fallback_profile]["enabled"] is True


def test_sglang_profiles_are_disabled_without_registered_routes():
    profiles = _sglang_profiles()
    registry_profiles = _registry_profiles()
    assert len(profiles) == 6
    assert all(
        profile["enabled"] is False
        for profile in profiles.values()
    )
    assert set(profiles).isdisjoint(registry_profiles)
