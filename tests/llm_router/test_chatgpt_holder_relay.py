"""Verify ChatGPT holder/relay rendering and relay virtual key scope."""

import os
from pathlib import Path
import subprocess


REPO_ROOT = Path(__file__).resolve().parents[2]


def test_chatgpt_holder_and_relay_contract(tmp_path):
    playbook = REPO_ROOT / "tests/llm_router/test_chatgpt_holder_relay.yml"
    env = {
        **os.environ,
        "ANSIBLE_LOCAL_TEMP": str(tmp_path / "ansible-tmp"),
        "PROXMOX_SUBDOMAIN": os.environ.get("PROXMOX_SUBDOMAIN", "pve.example.test"),
    }
    result = subprocess.run(
        ["ansible-playbook", str(playbook), "-i", "localhost,", "-c", "local"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=180,
        env=env,
    )
    assert result.returncode == 0, result.stdout + result.stderr
