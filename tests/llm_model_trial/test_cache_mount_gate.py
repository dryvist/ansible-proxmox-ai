"""Cache mount gates reject empty inventory paths before writes."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
PREPARE = ROOT / "roles/llm_model_trial/tasks/prepare.yml"
GPU_ENGINE_PLAYBOOK = ROOT / "playbooks/llm-serving-gpu-engines.yml"
GATE_NAME = "Require a declared writable model cache mount before trial downloads"
LLAMA_CPP_GATE_NAME = "Require a declared model cache mount before llama.cpp serving"
GATE_PROBE = "CACHE_MOUNT_GATE_PROBE"


def _run_gate(
    tmp_path: Path, cache_mount: str, gate: dict[str, object]
) -> subprocess.CompletedProcess:
    playbook = tmp_path / "cache-mount-gate.yml"
    ansible_tmp = tmp_path / "ansible-tmp"
    ansible_tmp.mkdir()
    playbook.write_text(
        yaml.safe_dump(
            [
                {
                    "name": "Check the model cache mount",
                    "hosts": "localhost",
                    "gather_facts": False,
                    "tasks": [
                        gate,
                        {
                            "name": GATE_PROBE,
                            "ansible.builtin.debug": {"msg": GATE_PROBE},
                        },
                    ],
                }
            ],
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    return subprocess.run(
        [
            "ansible-playbook",
            "-i",
            "localhost,",
            "-c",
            "local",
            "-e",
            json.dumps({"container_models_cache_mount_path": cache_mount}),
            str(playbook),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
        env=os.environ | {"ANSIBLE_LOCAL_TEMP": str(ansible_tmp)},
    )


def _run_prepare_gate(tmp_path: Path, cache_mount: str) -> subprocess.CompletedProcess:
    tasks = yaml.safe_load(PREPARE.read_text(encoding="utf-8"))
    gate = next(task for task in tasks if task.get("name") == GATE_NAME)
    return _run_gate(tmp_path, cache_mount, gate)


@pytest.mark.parametrize(("cache_mount", "admitted"), [("", False), ("/mnt/model-cache", True)])
def test_trial_requires_declared_cache_mount_before_download(
    tmp_path: Path, cache_mount: str, admitted: bool
) -> None:
    result = _run_prepare_gate(tmp_path, cache_mount)
    output = result.stdout + result.stderr

    assert (result.returncode == 0) is admitted, output
    assert (GATE_PROBE in output) is admitted, output
    if not admitted:
        assert "models_cache_mount_path" in output, output


@pytest.mark.parametrize(("cache_mount", "admitted"), [("", False), ("/mnt/model-cache", True)])
def test_llama_cpp_serving_requires_declared_cache_mount_before_converge(
    tmp_path: Path, cache_mount: str, admitted: bool
) -> None:
    plays = yaml.safe_load(GPU_ENGINE_PLAYBOOK.read_text(encoding="utf-8"))
    llama_cpp_play = next(
        play for play in plays if play.get("hosts") == "llm_gpu_serving_llama_cpp_group"
    )
    gate = next(
        task for task in llama_cpp_play["pre_tasks"] if task.get("name") == LLAMA_CPP_GATE_NAME
    )
    result = _run_gate(tmp_path, cache_mount, gate)
    output = result.stdout + result.stderr

    assert (result.returncode == 0) is admitted, output
    assert (GATE_PROBE in output) is admitted, output
    if not admitted:
        assert "models_cache_mount_path" in output, output
