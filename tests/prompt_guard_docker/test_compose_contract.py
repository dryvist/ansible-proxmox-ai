from __future__ import annotations

import os
import subprocess
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "prompt_guard_docker"


def test_compose_renders_the_prompt_guard_contract() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/prompt_guard_docker/test_compose_contract.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        env={**os.environ, "HF_TOKEN": "hf-env-test-token"},
        check=True,
    )


def test_disabled_default_skips_every_role_task() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/prompt_guard_docker/test_disabled_gate.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        check=True,
    )


def test_the_disabled_gate_is_the_role_s_first_task() -> None:
    defaults = yaml.safe_load((ROLE_ROOT / "defaults" / "main.yml").read_text(encoding="utf-8"))
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "main.yml").read_text(encoding="utf-8"))

    assert defaults["prompt_guard_docker_enabled"] is False
    assert defaults["prompt_guard_docker_image"] == (
        "ghcr.io/huggingface/text-embeddings-inference:cpu-1.10.1"
    )
    assert defaults["prompt_guard_docker_model_id"] == "meta-llama/Llama-Prompt-Guard-2-86M"
    assert defaults["prompt_guard_docker_port"] == 8081
    assert defaults["prompt_guard_docker_hf_token"] == "{{ lookup('env', 'HF_TOKEN') }}"

    assert tasks[0]["ansible.builtin.meta"] == "end_host"
    assert tasks[0]["when"] == "not (prompt_guard_docker_enabled | bool)"


def test_the_play_gates_every_include_and_the_inventory_maps_the_tag() -> None:
    orchestration = yaml.safe_load(
        (REPO_ROOT / "playbooks" / "ai-orchestration.yml").read_text(encoding="utf-8")
    )
    inventory_source = (REPO_ROOT / "inventory/load_tofu/add_lxc_host_groups.yml.j2").read_text()

    play = next(play for play in orchestration if play.get("hosts") == "prompt_guard_group")
    block = play["tasks"][0]["block"]
    gate = "prompt_guard_docker_enabled | default(false) | bool"
    gated = [task for task in block if isinstance(task, dict) and task.get("when") == gate]

    assert len(gated) == 3
    assert any(
        task.get("ansible.builtin.include_role", {}).get("name") == "prompt_guard_docker"
        for task in gated
    )
    assert any(
        task.get("ansible.builtin.include_role", {}).get("name") == "docker_engine"
        for task in gated
    )

    assert "['prompt_guard_group']" in inventory_source
    assert "if 'prompt-guard' in (item.value.tags | default([]))" in inventory_source
