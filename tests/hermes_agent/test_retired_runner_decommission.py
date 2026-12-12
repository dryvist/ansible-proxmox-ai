"""Keep retired Codex runner cleanup behind the live no-Codex Hermes config."""

from _collection_paths import hermes_role_root

import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from _role_files import include_file

ROLE = hermes_role_root("hermes_agent")
TASKS = ROLE / "tasks"


def _task(tasks: list[dict], name: str) -> dict:
    return next(task for task in tasks if task.get("name") == name)


RUNNER_PROCESS_TASKS = (
    "Look up the retired codex-runner account",
    "Stop processes owned by the retired codex-runner account",
    "Wait for retired codex-runner processes to stop",
)


def _write_stub(path: Path, body: str) -> None:
    path.write_text(f"#!/bin/sh\n{body}\n", encoding="utf-8")
    path.chmod(0o755)


@pytest.mark.parametrize(
    ("account_present", "check_mode", "process_alive", "expected_calls"),
    [
        (False, False, False, []),
        (True, False, False, ["pkill --signal TERM --uid codex-runner", "pgrep --uid codex-runner"]),
        (True, True, False, []),
        (True, True, True, []),
    ],
    ids=("account-absent", "no-processes", "check-mode-no-processes", "check-mode-live-process"),
)
def test_runner_kill_and_wait_accept_no_matching_process(
    tmp_path, account_present, check_mode, process_alive, expected_calls
) -> None:
    """Run the real lookup, kill and wait tasks against stubs.

    Only the kill and the process probe are recorded. An absent account skips
    both. In check mode neither the kill nor the wait runs, so a live process
    cannot fail the check run.
    """
    cleanup = yaml.safe_load((TASKS / "decommission_retired_runner.yml").read_text())
    selected = [_task(cleanup, name) for name in RUNNER_PROCESS_TASKS]
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    calls = tmp_path / "calls.txt"
    record = f'echo "$(basename "$0") $*" >> {shlex.quote(str(calls))}'
    if account_present:
        getent = (
            'test "$1 $2" = "passwd codex-runner" || exit 2\n'
            'echo "codex-runner:x:994:994::/var/lib/codex-runner:/usr/sbin/nologin"'
        )
    else:
        getent = "exit 2"
    _write_stub(bin_dir / "getent", getent)
    _write_stub(bin_dir / "pkill", f"{record}\nexit 1")
    _write_stub(bin_dir / "pgrep", f"{record}\nexit {0 if process_alive else 1}")

    playbook = tmp_path / "playbook.yml"
    playbook.write_text(
        yaml.safe_dump([{"hosts": "localhost", "connection": "local", "gather_facts": False,
                         "tasks": selected}], sort_keys=False),
        encoding="utf-8",
    )
    inventory = tmp_path / "inventory.yml"
    inventory.write_text(
        yaml.safe_dump({"all": {"hosts": {"localhost": {
            "ansible_connection": "local",
            "ansible_python_interpreter": sys.executable,
        }}}}),
        encoding="utf-8",
    )
    ansible_config = tmp_path / "ansible.cfg"
    ansible_config.write_text("", encoding="utf-8")
    env = os.environ.copy()
    env["PATH"] = f"{bin_dir}{os.pathsep}{env.get('PATH', '')}"
    env["ANSIBLE_CONFIG"] = str(ansible_config)
    command = [shutil.which("ansible-playbook"), str(playbook), "-i", str(inventory)]
    if check_mode:
        command.append("--check")
    result = subprocess.run(command, cwd=tmp_path, env=env, capture_output=True, text=True)

    assert result.returncode == 0, result.stdout + result.stderr
    recorded = calls.read_text(encoding="utf-8").splitlines() if calls.exists() else []
    assert recorded == expected_calls
