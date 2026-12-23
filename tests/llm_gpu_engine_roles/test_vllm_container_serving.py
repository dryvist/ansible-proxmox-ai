"""Render and profile contract tests for the vllm_container_serving role."""

from __future__ import annotations

import json
from pathlib import Path

import jinja2
import yaml

from test_engine_profiles import _registry_profiles

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles/vllm_container_serving"


def _load_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _render_default_profile(port: int = 8000) -> str:
    engine_defaults = _load_yaml(ROLE_ROOT / "defaults/main/00-engine.yml")
    profiles_defaults = _load_yaml(ROLE_ROOT / "defaults/main/10-profiles.yml")
    families_defaults = _load_yaml(ROLE_ROOT / "defaults/main/11-profile-families.yml")

    env = jinja2.Environment(keep_trailing_newline=True, trim_blocks=True)
    env.filters["to_json"] = lambda val, **kw: json.dumps(val, **kw)
    env.filters["combine"] = lambda value, updates: {**value, **updates}

    context = {
        **engine_defaults,
        **profiles_defaults,
        **families_defaults,
        "ansible_facts": {"default_ipv4": {"address": "LISTEN_ADDRESS"}},
        "container_models_cache_mount_path": "/var/cache",
        "tofu_data": {"constants": {"service_ports": {"llm_fast_api": port}}},
        "llm_active_profile": "qwen4-35b-a3b-fp8-vllm-container",
        "llm_gpu_active_profiles_by_engine": {
            "vllm_container": "qwen4-35b-a3b-fp8-vllm-container"
        },
        "nvidia_gpu_guest_registry_by_profile": _registry_profiles(),
    }

    # Resolve Jinja2 expressions in defaults iteratively.
    def resolve(value):
        if isinstance(value, str) and "{{" in value:
            stripped = value.strip()
            if stripped.startswith("{{") and stripped.endswith("}}") and stripped.count("{{") == 1:
                return env.compile_expression(stripped[2:-2].strip())(context)
            return env.from_string(value).render(context)
        if isinstance(value, dict):
            return {k: resolve(v) for k, v in value.items()}
        if isinstance(value, list):
            return [resolve(v) for v in value]
        return value

    context["vllm_container_serving_active_profile"] = resolve(
        context["vllm_container_serving_active_profile"]
    )
    for _ in range(3):
        for key in list(context):
            context[key] = resolve(context[key])

    profile = context["vllm_container_serving_profiles_core"]["qwen4-35b-a3b-fp8-vllm-container"]
    template = env.from_string((ROLE_ROOT / "templates/vllm-container.container.j2").read_text(encoding="utf-8"))
    return template.render(vllm_container_serving_profile=profile)


def test_qwen4_vllm_container_profile_declares_expected_serving_figures() -> None:
    profiles = _load_yaml(ROLE_ROOT / "defaults/main/10-profiles.yml")["vllm_container_serving_profiles_core"]
    qwen4 = profiles["qwen4-35b-a3b-fp8-vllm-container"]

    assert qwen4["enabled"] is True
    assert qwen4["engine"] == "vllm_container"
    assert qwen4["max_num_seqs"] == 16
    assert qwen4["max_model_len"] == 524288


def test_inventory_selects_only_unassigned_guests_for_the_container_profile() -> None:
    tasks = _load_yaml(REPO_ROOT / "inventory/load_tofu/add_profile_guest_groups.yml")
    task = next(
        item
        for item in tasks
        if item.get("ansible.builtin.add_host", {}).get("groups")
        == "llm_gpu_serving_vllm_container_group"
    )
    environment = jinja2.Environment()

    def selected(tags: list[str], identity: str | None, profile: str) -> bool:
        context = {
            "item": {"key": "fixture", "value": {"tags": tags, "llm_gpu_engine_identity": identity}},
            "hostvars": {"fixture": {"llm_active_profile": profile}},
        }
        return all(environment.compile_expression(condition)(context) for condition in task["when"])

    active = "qwen4-35b-a3b-fp8-vllm-container"
    assert selected(["nvidia-gpu", "llm-vllm"], "", active)
    assert not selected(["nvidia-gpu", "llm-vllm"], "", "qwen4-35b-a3b-ud-q6-k-xl")
    assert not selected(["nvidia-gpu", "llm-vllm"], "vllm", active)


def test_quadlet_template_renders_expected_qwen4_unit() -> None:
    port = 8000
    registry_profile = _registry_profiles()["qwen4-35b-a3b-fp8-vllm-container"]
    model_dir = f"/var/cache/models/{registry_profile['upstream_model_id']}"
    rendered = _render_default_profile(port=port)
    served_model_names = " ".join(registry_profile["served_model_ids"])

    expected = f"""[Unit]
Description=vLLM serving qwen4-35b-a3b
After=network-online.target
Conflicts=llm-gpu-serving-qwen4-35b-a3b-ud-q6-k-xl.service

[Container]
ContainerName=vllm-qwen4
Image=docker.io/vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286
AddDevice=nvidia.com/gpu=all
Network=host
PodmanArgs=--ipc=host
Volume={model_dir}:/model:ro
Environment=VLLM_USE_RUST_FRONTEND=1
Environment=HF_HUB_OFFLINE=1
Exec=/model --host 0.0.0.0 --port {port} --served-model-name {served_model_names} --trust-remote-code --enable-prefix-caching --max-model-len 524288 --max-num-seqs 16 --max-num-batched-tokens 8192 --gpu-memory-utilization 0.95 --scheduling-policy priority --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4 --speculative-config '{{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}}' --kv-cache-metrics

[Service]
Restart=on-failure
RestartSec=20
TimeoutStartSec=1800

[Install]
WantedBy=multi-user.target
"""
    assert rendered == expected
