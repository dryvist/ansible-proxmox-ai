"""Hermes purges stored Nous identities through its own auth API."""

from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess
import sys

import yaml

from test_profile_contract import ROLE_ROOT


PURGE_TASKS_PATH = ROLE_ROOT / "tasks" / "nous_identity_purge.yml"
MAIN_TASKS_PATH = ROLE_ROOT / "tasks" / "main.yml"
PURGE_TASKS = yaml.safe_load(PURGE_TASKS_PATH.read_text())


def _command_tasks() -> list[dict]:
    return [task for task in PURGE_TASKS if "ansible.builtin.command" in task]


def test_version_assert_pins_the_verified_hermes_api() -> None:
    version_assert = PURGE_TASKS[0]

    assert "ansible.builtin.assert" in version_assert
    assert version_assert["ansible.builtin.assert"]["that"] == [
        'hermes_agent_version == "0.23.6"'
    ]
    fail_msg = version_assert["ansible.builtin.assert"]["fail_msg"].lower()
    assert "logout" in fail_msg
    assert "clear_dead_guest" in fail_msg
    assert "rechecked on upgrade" in fail_msg


def _run_purge(
    tmp_path: Path, state: dict, purge: str
) -> tuple[subprocess.CompletedProcess[str], dict]:
    home = tmp_path / "home"
    home.mkdir()
    state_file = home / "state.json"
    state_file.write_text(json.dumps(state))

    pkg = tmp_path / "hermes_cli"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("")
    (pkg / "auth.py").write_text(
        "import json, os\n"
        "from pathlib import Path\n"
        "def _path(): return Path(os.environ['HERMES_HOME']) / 'state.json'\n"
        "def _load_auth_store(): return json.loads(_path().read_text())\n"
        "def _load_provider_state(store, p): return (store.get('providers') or {}).get(p)\n"
        "def logout_command(args):\n"
        "    s = _load_auth_store()\n"
        "    (s.get('providers') or {}).pop(args.provider, None)\n"
        "    (s.get('credential_pool') or {}).pop(args.provider, None)\n"
        "    _path().write_text(json.dumps(s))\n"
        "    print(f'Logged out of {args.provider}')\n"
    )
    (pkg / "anon_auth.py").write_text(
        "import json\n"
        "from hermes_cli.auth import _load_auth_store, _path\n"
        "def is_guest_state(st): return bool(st and st.get('guest'))\n"
        "def clear_dead_guest(_reason):\n"
        "    s = _load_auth_store()\n"
        "    if (s.get('providers') or {}).get('nous', {}).get('guest'):\n"
        "        s['providers'].pop('nous', None)\n"
        "        _path().write_text(json.dumps(s))\n"
    )
    (pkg / "auth_nous.py").write_text(
        "from hermes_cli.auth import _load_auth_store\n"
        "def _read_shared_nous_state(): return _load_auth_store().get('shared')\n"
    )

    script = _command_tasks()[0]["ansible.builtin.command"]["argv"][2]
    proc = subprocess.run(
        [sys.executable, "-c", script],
        env={
            **os.environ,
            "HERMES_HOME": str(home),
            "HERMES_NOUS_PURGE": purge,
            "PYTHONPATH": str(tmp_path),
        },
        capture_output=True,
        text=True,
        check=True,
    )
    return proc, json.loads(state_file.read_text())


def test_purge_removes_providers_and_credential_pool(tmp_path: Path) -> None:
    state = {"providers": {"nous": {"token": "x"}}, "credential_pool": {"nous": {"token": "y"}}}
    proc, _ = _run_purge(tmp_path, state, "true")
    result = json.loads(proc.stdout.splitlines()[-1])

    assert "Logged out of " in proc.stdout
    assert result["held"] == []


def test_check_mode_leaves_state_unchanged_and_reports_held(tmp_path: Path) -> None:
    state = {"providers": {"nous": {"token": "x"}}, "credential_pool": {"nous": {"token": "y"}}}
    proc, final_state = _run_purge(tmp_path, state, "false")
    result = json.loads(proc.stdout.splitlines()[-1])

    assert final_state == state
    assert result["held"] == ["providers", "credential_pool"]


def test_purge_reports_guest_removed(tmp_path: Path) -> None:
    state = {"providers": {"nous": {"guest": True}}}
    proc, _ = _run_purge(tmp_path, state, "true")
    result = json.loads(proc.stdout.splitlines()[-1])

    assert result["guest_removed"] is True
    assert result["held"] == []


def test_purge_command_has_no_log_and_runs_in_check_mode() -> None:
    task = _command_tasks()[0]
    assert task["no_log"] is True
    assert task["check_mode"] is False


def test_purge_never_edits_auth_files_directly() -> None:
    forbidden_modules = {"copy", "template", "lineinfile", "blockinfile"}

    for task in PURGE_TASKS:
        assert all(key.rsplit(".", 1)[-1] not in forbidden_modules for key in task)
        file_action = next(
            (value for key, value in task.items() if key.rsplit(".", 1)[-1] == "file"),
            {},
        )
        assert file_action.get("state") != "absent"

    python_code = "\n".join(
        repr(task["ansible.builtin.command"])
        for task in _command_tasks()
        if "hermes_agent_venv_python" in repr(task)
    )
    assert "clear_dead_guest" in python_code
    assert "_load_auth_store" in python_code
    assert "_read_shared_nous_state" in python_code
    assert re.search(
        r"\bopen\s*\(|\.write_text\s*\(|\.write_bytes\s*\(|json\.dump\s*\(|"
        r"\.unlink\s*\(|os\.(?:remove|unlink|replace)\s*\(",
        python_code,
    ) is None


def test_main_imports_the_purge_with_profile_environment_tasks() -> None:
    main_tasks = yaml.safe_load(MAIN_TASKS_PATH.read_text())

    assert any(
        task.get("ansible.builtin.import_tasks") == "nous_identity_purge.yml"
        and task.get("tags") == "hermes_profiles_env"
        for task in main_tasks
    )
