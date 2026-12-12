"""Hermes purges stored Nous identities through its own auth API."""

from __future__ import annotations

import re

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
        'hermes_agent_version == "0.23.5"'
    ]
    fail_msg = version_assert["ansible.builtin.assert"]["fail_msg"].lower()
    assert "logout" in fail_msg
    assert "clear_dead_guest" in fail_msg
    assert "rechecked on upgrade" in fail_msg


def test_purge_logs_out_and_clears_a_guest_through_hermes() -> None:
    command_text = "\n".join(repr(task["ansible.builtin.command"]) for task in _command_tasks())

    assert "logout" in command_text
    assert "--provider" in command_text
    assert "nous" in command_text
    assert "clear_dead_guest" in command_text

    guest_cleanup = next(
        task for task in _command_tasks() if "clear_dead_guest" in repr(task)
    )
    code = repr(guest_cleanup["ansible.builtin.command"])
    assert "_load_auth_store" in code
    assert "_load_provider_state" in code
    assert "is_guest_state" in code
    assert "NOUS_GUEST_BEFORE" in code
    assert "NOUS_GUEST_AFTER" in code
    assert "NOUS_GUEST_BEFORE=true" in guest_cleanup["changed_when"]
    assert "NOUS_GUEST_AFTER=false" in guest_cleanup["changed_when"]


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


def test_postcheck_covers_profile_and_shared_stores_under_no_log() -> None:
    postcheck = next(
        task for task in _command_tasks() if "_read_shared_nous_state" in repr(task)
    )
    command_text = repr(postcheck["ansible.builtin.command"])

    assert postcheck["no_log"] is True
    assert "_load_auth_store" in command_text
    assert "providers" in command_text
    assert "credential_pool" in command_text
    assert "_read_shared_nous_state" in command_text
    assert "shared_nous_identity" in command_text

    postcheck_assert = next(
        task for task in PURGE_TASKS if task.get("name", "").startswith("Assert no Nous identity")
    )
    fail_msg = postcheck_assert["ansible.builtin.assert"]["fail_msg"]
    assert "profile" in fail_msg
    assert "providers" in fail_msg
    assert "credential_pool" in fail_msg
    assert "shared/nous_auth.json" in fail_msg


def test_main_imports_the_purge_with_profile_environment_tasks() -> None:
    main_tasks = yaml.safe_load(MAIN_TASKS_PATH.read_text())

    assert any(
        task.get("ansible.builtin.import_tasks") == "nous_identity_purge.yml"
        and task.get("tags") == "hermes_profiles_env"
        for task in main_tasks
    )


def test_postcheck_runs_in_check_mode() -> None:
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "nous_identity_purge.yml").read_text())
    post = next(t for t in tasks if t.get("register") == "hermes_agent_nous_postcheck")
    assert post["check_mode"] is False
