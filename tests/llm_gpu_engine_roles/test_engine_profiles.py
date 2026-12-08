"""Check that engine roles own disjoint profiles and retain registry contracts."""

from __future__ import annotations

import configparser
import json
import os
from pathlib import Path

import jinja2
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
NVIDIA_ROOT = REPO_ROOT / "roles/nvidia_gpu_guest"
VLLM_ROOT = REPO_ROOT / "roles/vllm_serving"
LLAMACPP_ROOT = REPO_ROOT / "roles/llamacpp_serving"
LEGACY_ROOT = REPO_ROOT / "roles/llm_gpu_serving"
REGISTRY_FILES = (
    REPO_ROOT / "llm-models.d/60-gpu.yml",
    REPO_ROOT / "llm-models.d/61-gpu-sweeps.yml",
    REPO_ROOT / "llm-models.d/62-gpu-matrix.yml",
)
ARTIFACT_FILES = tuple(sorted((REPO_ROOT / "llm-models.d").glob("*artifacts*.yml")))
MODEL_CATALOG_RELATIVE_PATH = Path(
    "ansible_collections/dryvist/homelab/roles/llm_model_catalog/files/model-catalog.json"
)


def _vllm_profiles() -> dict:
    core = yaml.safe_load((VLLM_ROOT / "defaults/main/10-profiles.yml").read_text(encoding="utf-8"))[
        "vllm_serving_profiles_core"
    ]
    families = yaml.safe_load(
        (VLLM_ROOT / "defaults/main/11-profile-families.yml").read_text(encoding="utf-8")
    )["vllm_serving_profiles_specialized"]
    return {**core, **families}


def _profiles() -> dict:
    vllm = _vllm_profiles()
    llamacpp = yaml.safe_load(
        (LLAMACPP_ROOT / "defaults/main/10-profiles.yml").read_text(encoding="utf-8")
    )["llamacpp_serving_profiles"]
    return {**vllm, **llamacpp}


def _artifacts() -> list[dict]:
    return [
        artifact
        for path in ARTIFACT_FILES
        for key, entries in yaml.safe_load(path.read_text(encoding="utf-8")).items()
        if key.startswith("_llm_model_artifacts") or key.endswith("_artifacts")
        for artifact in entries
    ]


def _catalog_model(model_name: str) -> dict:
    configured_paths = os.environ.get("ANSIBLE_COLLECTIONS_PATH") or os.environ.get(
        "ANSIBLE_COLLECTIONS_PATHS"
    )
    if configured_paths is None:
        config = configparser.ConfigParser()
        config.read(REPO_ROOT / "ansible.cfg")
        configured_paths = config.get("defaults", "collections_path", fallback="")
    roots = [Path(path).expanduser() for path in configured_paths.split(os.pathsep) if path]
    if not roots:
        roots = [
            Path.home() / ".ansible/collections",
            Path("/usr/share/ansible/collections"),
        ]
    catalog_path = next(
        (
            root / MODEL_CATALOG_RELATIVE_PATH
            for root in roots
            if (root / MODEL_CATALOG_RELATIVE_PATH).is_file()
        ),
        None,
    )
    assert catalog_path is not None, (
        "Install homelab-contracts before checking GPU catalog limits."
    )
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    matches = [
        model
        for model in catalog["llm_model_catalog_models"]
        if model["name"] == model_name
    ]
    assert len(matches) == 1, f"Expected one homelab-contracts catalog model named {model_name}."
    return matches[0]


def _registry_entries() -> list[dict]:
    return [
        entry
        for path in REGISTRY_FILES
        for key, entries in yaml.safe_load(path.read_text(encoding="utf-8")).items()
        if key.startswith("_llm_registry_gpu")
        for entry in entries
    ]


def _registry_profiles() -> dict:
    entries = _registry_entries()
    artifacts = _artifacts()
    by_id = {artifact["artifact_id"]: artifact for artifact in artifacts}
    return {
        entry["profile"]: {
            **entry,
            "artifact": by_id[entry["artifact_id"]],
            "upstream_model_id": by_id[entry["artifact_id"]]["hf_repo"],
            "served_model_ids": [
                entry["client_model_id"],
                by_id[entry["artifact_id"]]["hf_repo"],
                *[
                    by_id[artifact_id]["hf_repo"]
                    for artifact_id in entry.get("additional_served_model_artifact_ids", [])
                ],
            ],
        }
        for entry in entries
    }


def _comment_filter(text: str) -> str:
    return "\n".join(f"# {line}" if line else "#" for line in str(text).splitlines())


def _render(profile_name: str, profile: dict) -> str:
    is_vllm = profile["engine"] == "vllm"
    role_root = VLLM_ROOT if is_vllm else LLAMACPP_ROOT
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(role_root / "templates"),
        trim_blocks=True,
        lstrip_blocks=False,
        undefined=jinja2.StrictUndefined,
    )
    env.filters["comment"] = _comment_filter
    env.filters["mandatory"] = lambda value, message="": value
    env.filters["to_json"] = json.dumps
    env.filters["combine"] = lambda value, updates: {**value, **updates}
    resolved_profile = {
        **profile,
        "port": env.from_string(str(profile["port"])).render(
            nvidia_gpu_guest_api_port=10434,
            llm_gpu_serving_api_port=10434,
            llm_gpu_serving_co_resident_api_port=10435,
        ),
    }
    registry_model = _registry_profiles()[profile_name]
    common = {
        "ansible_managed": "Managed by Ansible",
        "ansible_facts": {"default_ipv4": {"address": "LISTEN_ADDRESS"}},
        "nvidia_gpu_guest_user": "llm-gpu-serving",
        "nvidia_gpu_guest_group": "llm-gpu-serving",
        "nvidia_gpu_guest_data_dir": "/var/lib/llm-gpu-serving",
        "nvidia_gpu_guest_model_cache_path": "/cache/models",
        "nvidia_gpu_guest_venv": "/opt/llm-gpu-serving/venv",
        "nvidia_gpu_guest_cuda_home": "/usr/local/cuda-X.Y",
        "nvidia_gpu_guest_hf_home": "HF_CACHE_HOME",
        "nvidia_gpu_guest_listen_host": "LISTEN_ADDRESS",
    }
    if is_vllm:
        template = "vllm-serving.service.j2"
        values = {
            **common,
            "vllm_serving_profile_name": profile_name,
            "vllm_serving_profile": resolved_profile,
            "vllm_serving_profile_registry_model": registry_model,
            "vllm_serving_profile_model_dir": f"/cache/models/{registry_model['artifact']['hf_repo']}",
            "nvidia_gpu_guest_artifacts_by_id": {
                artifact["artifact_id"]: artifact for artifact in _artifacts()
            },
        }
    else:
        template = "llamacpp-serving.service.j2"
        values = {
            **common,
            "llamacpp_serving_install_dir": "/opt/llm-gpu-serving/llama.cpp",
            "llamacpp_serving_server_bin": "/opt/llm-gpu-serving/llama.cpp/llama-server",
            "llamacpp_serving_profile_name": profile_name,
            "llamacpp_serving_profile": resolved_profile,
            "llamacpp_serving_profile_registry_model": registry_model,
            "llamacpp_serving_profile_model_dir": f"/cache/models/{registry_model['artifact']['hf_repo']}",
        }
    return env.get_template(template).render(**values)


def _exec_start(unit: str) -> str:
    start = unit.split("ExecStart=", maxsplit=1)[1].split("\n\n[Install]", maxsplit=1)[0]
    return start.replace("\\\n", " ").strip()


def test_named_profiles_carry_the_serving_contract():
    profiles = _profiles()
    assert {"small", "flash-next-64k-8-fp8-mtp", "max", "glm-flash"} <= set(profiles)
    common = {"engine", "max_model_len", "max_num_seqs", "port"}
    vllm_only = {
        "linear_backend",
        "moe_backend",
        "gpu_memory_utilization",
        "enable_auto_tool_choice",
        "tool_call_parser",
        "reasoning_parser",
    }
    assert all(common <= profile.keys() for profile in profiles.values())
    assert all(
        vllm_only <= profile.keys() for profile in profiles.values() if profile["engine"] == "vllm"
    )
    assert {name: profiles[name]["engine"] for name in ("small", "flash-next-64k-8-fp8-mtp", "max", "glm-flash")} == {
        "small": "llama_cpp",
        "flash-next-64k-8-fp8-mtp": "vllm",
        "max": "llama_cpp",
        "glm-flash": "llama_cpp",
    }
    # Registry equality across every engine lives in test_sglang_profiles.py.
    assert {
        name for name, profile in profiles.items() if profile.get("enabled", True)
    } - {"max"} <= set(_registry_profiles())
    assert profiles["flash-next-64k-8-fp8-mtp"]["enabled"] is False
    assert all(
        profile["enabled"] is False
        for name, profile in profiles.items()
        if name.startswith("flash-next-")
    )
    assert all("artifact_id" not in profile and "quant" not in profile for profile in profiles.values())
    assert all("model_id" not in profile and "served_model_name" not in profile for profile in profiles.values())
    assert [profiles[name]["max_num_seqs"] for name in ("flash-next-64k-8-fp8-mtp", "small", "max")] == [8, 4, 1]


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
        not {"quant", "gguf_file"} & profile.keys() for profile in _profiles().values()
    )

    profiles = _registry_profiles()
    assert profiles["small"]["artifact_id"] == "qwen35-9b-q4-k-m"
    assert all(
        model["artifact"]["use"] == "serving"
        for name, model in profiles.items()
        if name != "max"
    )
    assert profiles["max"]["enabled"] is False
    assert profiles["max"]["servable"] is False
    assert profiles["max"]["artifact"]["artifact_id"] == "flash-next-iq3-s"
    assert profiles["max"]["artifact"]["use"] == "benchmark-only"
    assert profiles["small"]["artifact"]["engines"] == ["llama_cpp"]
    q6_artifact = next(
        artifact
        for artifact in artifacts
        if artifact["artifact_id"] == "qwen4-35b-a3b-ud-q6-k-xl"
    )
    assert q6_artifact["engines"] == ["llama_cpp"]
    assert q6_artifact["format"] == "GGUF"


def test_registry_artifact_engine_check_uses_the_runtime_profile():
    tasks = yaml.safe_load((NVIDIA_ROOT / "tasks/load-registry.yml").read_text(encoding="utf-8"))
    check = next(
        task
        for task in tasks
        if task["name"] == "Assert each serving profile resolves to exactly one artifact"
    )
    condition = check["ansible.builtin.assert"]["that"][-1]

    assert "nvidia_gpu_guest_profiles[item.key].engine" in condition


def test_each_vllm_profile_renders_its_runtime_flags():
    profiles = _profiles()
    registry_profiles = _registry_profiles()
    for name, profile in profiles.items():
        if profile["engine"] != "vllm" or not profile.get("enabled", True):
            continue
        exec_start = _exec_start(_render(name, profile))
        registry_model_id = registry_profiles[name]["upstream_model_id"]
        artifact = registry_profiles[name]["artifact"]
        tool_parser = artifact.get("tool_call_parser", profile["tool_call_parser"])
        reasoning_parser = artifact.get("reasoning_parser", profile["reasoning_parser"])
        assert f"vllm serve /cache/models/{registry_model_id}" in exec_start
        assert f"--served-model-name {registry_model_id}" in exec_start
        assert "--port 10434" in exec_start
        assert "--scheduling-policy priority" in exec_start
        assert f"--max-model-len {profile['max_model_len']}" in exec_start
        assert f"--max-num-seqs {profile['max_num_seqs']}" in exec_start
        assert f"--gpu-memory-utilization {profile['gpu_memory_utilization']}" in exec_start
        assert "--enable-auto-tool-choice" in exec_start
        assert f"--tool-call-parser {tool_parser}" in exec_start
        assert f"--reasoning-parser {reasoning_parser}" in exec_start
        if "kv_cache_dtype" in profile:
            assert f"--kv-cache-dtype {profile['kv_cache_dtype']}" in exec_start
        if artifact.get("trust_remote_code"):
            assert "--trust-remote-code" in exec_start
        if plugin := artifact.get("reasoning_parser_plugin"):
            assert f"--reasoning-parser-plugin /cache/models/{registry_model_id}/{plugin}" in exec_start
        assert "{{" not in exec_start


def test_vllm_profiles_leave_quantization_to_the_checkpoint():
    profiles = _profiles()
    qwen36 = _exec_start(_render("qwen36-35b-a3b", profiles["qwen36-35b-a3b"]))
    assert "--quantization" not in qwen36
    assert "--kv-cache-dtype auto" in qwen36


def test_only_enabled_profiles_are_rendered_and_checked_by_the_role():
    for role_root in (VLLM_ROOT, REPO_ROOT / "roles/sglang_serving", LLAMACPP_ROOT):
        render_tasks = yaml.safe_load((role_root / "tasks/render-units.yml").read_text(encoding="utf-8"))
        main_tasks = yaml.safe_load((role_root / "tasks/main.yml").read_text(encoding="utf-8"))
        activate_tasks = yaml.safe_load((role_root / "tasks/activate.yml").read_text(encoding="utf-8"))
        validation_tasks = yaml.safe_load((role_root / "tasks/validate-profiles.yml").read_text(encoding="utf-8"))
        render_unit = next(task for task in render_tasks if task.get("name", "").startswith("Render one systemd"))
        profile_validation = next(
            task for task in validation_tasks if task.get("name") == "Validate every GPU serving profile"
        )
        profile_state = next(task for task in activate_tasks if task.get("name", "").startswith("Check profile service states"))
        retire = next(task for task in activate_tasks if task.get("name", "").startswith("Retire units for disabled"))
        assert any(task.get("ansible.builtin.include_tasks") == "validate-profiles.yml" for task in main_tasks)
        assert render_unit["when"] == "item.value.enabled | default(true)"
        assert "notify" not in render_unit
        restart = next(task for task in render_tasks if "notify" in task)
        assert "active_profile" in restart["when"]
        assert profile_validation["when"] == "item.value.enabled | default(true)"
        assert profile_state["when"] == "item.value.enabled | default(true)"
        assert "not (item.value.enabled | default(true))" in retire["when"]
        retire_tasks = yaml.safe_load((role_root / "tasks/retire-disabled-profile.yml").read_text(encoding="utf-8"))
        assert any(task.get("ansible.builtin.systemd", {}).get("state") == "stopped" for task in retire_tasks)
        assert any(task.get("ansible.builtin.file", {}).get("state") == "absent" for task in retire_tasks)
