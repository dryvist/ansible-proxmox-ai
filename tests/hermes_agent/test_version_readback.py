"""The post-converge gate must read the installed Hermes version back and
compare it against the pin — a readback that silently reports 'unknown' must
never pass — and finalize.yml must end with one summary line per host for the
unattended weekly run. Structural checks only: no host needed."""
from __future__ import annotations

from pathlib import Path

import yaml

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def _tasks(path: Path) -> list[dict]:
    return yaml.safe_load(path.read_text())


def _gate_block() -> list[dict]:
    gate = next(task for task in _tasks(ROLE / "tasks" / "verify.yml") if "block" in task)
    return gate["block"]


def test_version_readback_tasks_never_report_changed():
    commands = [task for task in _gate_block() if "ansible.builtin.command" in task]
    cli = next(
        task for task in commands
        if "'--version'" in str(task["ansible.builtin.command"].get("argv", ""))
    )
    # The profile pin itself is checked by test_satellite_profile_pin.py.
    assert "[hermes_agent_bin] + hermes_agent_cli_profile_args" in cli["ansible.builtin.command"]["argv"]
    assert cli["changed_when"] is False
    # A CLI that cannot report its version fails the gate.
    assert "failed_when" not in cli


def test_installed_version_assert_compares_against_the_pin():
    asserts = [task for task in _gate_block() if "ansible.builtin.assert" in task]
    version_asserts = [
        task for task in asserts
        if any(
            "hermes_agent_installed_version" in that
            for that in task["ansible.builtin.assert"]["that"]
        )
    ]
    assert version_asserts, "the version readback assert is missing from the gate block"
    that = " ".join(version_asserts[0]["ansible.builtin.assert"]["that"])
    assert "hermes_agent_installed_version == hermes_agent_version" in that
    # A mismatch must name both values.
    assert "hermes_agent_installed_version" in version_asserts[0]["ansible.builtin.assert"]["fail_msg"]
    assert "hermes_agent_version" in version_asserts[0]["ansible.builtin.assert"]["fail_msg"]


def test_finalize_ends_with_the_readback_summary_line():
    summary = _tasks(ROLE / "tasks" / "finalize.yml")[-1]
    debug = summary["ansible.builtin.debug"]
    msg = debug["msg"] if isinstance(debug, dict) else debug
    assert msg.startswith("hermes readback:")
    assert "hermes_agent_version" in msg
    assert "hermes_agent_gateway_state" in msg
    # Pure reporting: no state change, no handler notification.
    assert summary["changed_when"] is False
    assert summary.get("notify") is None


def test_gateway_must_start_after_its_source_was_written():
    gate = _gate_block()
    find = next(
        task for task in gate
        if task.get("ansible.builtin.command", {}).get("argv", [None])[0] == "find"
    )
    argv = find["ansible.builtin.command"]["argv"]
    assert argv[argv.index("-newermt") + 1] == (
        "{{ hermes_agent_gateway_state.status.ExecMainStartTimestamp }}"
    )
    assert argv[argv.index("-path") + 1] == "{{ hermes_agent_venv }}"
    assert find["changed_when"] is False
    register = find["register"]
    assert any(
        f"{register}.stdout | length == 0" in that
        for task in gate if "ansible.builtin.assert" in task
        for that in task["ansible.builtin.assert"]["that"]
    )
