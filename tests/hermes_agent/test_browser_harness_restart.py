"""Reload Browser Harness when its client changes or its protocol is stale."""
from pathlib import Path

import yaml

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
RESTART = "Reload browser-harness daemon"


def _tasks(path: Path) -> list[dict]:
    return yaml.safe_load(path.read_text())


def test_browser_use_install_notifies_browser_harness_reload():
    browser_tasks = _tasks(ROLE / "tasks" / "browser.yml")
    browser_use_install = next(
        task
        for task in browser_tasks
        if task["name"] == "Install the official Browser Use CLI into the Hermes venv"
    )

    assert RESTART in browser_use_install["notify"]


def test_browser_use_protocol_probe_notifies_browser_harness_reload():
    browser_tasks = _tasks(ROLE / "tasks" / "browser.yml")
    probe = next(
        task
        for task in browser_tasks
        if task["name"] == "Probe Browser Use daemon protocol compatibility"
    )
    handler = next(
        task for task in _tasks(ROLE / "handlers" / "main.yml") if task["name"] == RESTART
    )

    assert probe["ansible.builtin.command"]["argv"] == [
        "timeout",
        "{{ hermes_agent_verify_browser_use_timeout }}",
        "{{ hermes_agent_venv }}/bin/browser-use",
    ]
    assert probe["ansible.builtin.command"]["stdin"] == (
        'print("browser-harness protocol probe")'
    )
    assert probe["changed_when"] == (
        "'daemon-outdated' in hermes_agent_browser_harness_probe.stderr"
    )
    assert probe["register"] == "hermes_agent_browser_harness_probe"
    assert probe["failed_when"] is False
    assert probe["notify"] == RESTART
    assert probe["when"] == "not ansible_check_mode"
    assert probe["become"] is True
    assert probe["become_user"] == handler["become_user"]
    assert probe["environment"] == handler["environment"]


def test_browser_harness_reload_flushes_before_verification():
    main_tasks = _tasks(ROLE / "tasks" / "main.yml")
    browser_index = next(
        index
        for index, task in enumerate(main_tasks)
        if task.get("ansible.builtin.import_tasks") == "browser.yml"
    )
    finalize_index = next(
        index
        for index, task in enumerate(main_tasks)
        if task.get("ansible.builtin.import_tasks") == "finalize.yml"
    )
    assert browser_index < finalize_index

    finalize_tasks = _tasks(ROLE / "tasks" / "finalize.yml")
    flush_index = next(
        index
        for index, task in enumerate(finalize_tasks)
        if task["name"] == "Flush handlers so config/unit changes apply before verification"
    )
    verify_index = next(
        index
        for index, task in enumerate(finalize_tasks)
        if any(
            child.get("ansible.builtin.import_tasks") == "verify.yml"
            for child in task.get("block", [])
        )
    )
    assert finalize_tasks[flush_index]["ansible.builtin.meta"] == "flush_handlers"
    assert flush_index < verify_index


def test_browser_harness_reload_handler_runs_reload():
    handler = next(
        task for task in _tasks(ROLE / "handlers" / "main.yml") if task["name"] == RESTART
    )

    assert handler["ansible.builtin.command"]["argv"] == [
        "{{ hermes_agent_venv }}/bin/browser-harness",
        "--reload",
    ]
