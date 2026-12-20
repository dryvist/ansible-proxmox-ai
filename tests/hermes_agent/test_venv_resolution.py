"""A run scoped away from the runtime install still names the venv upstream selected, not a guessed path."""

from __future__ import annotations

from pathlib import Path

import yaml

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def _tasks(name: str) -> list[dict]:
    return yaml.safe_load((ROLE_ROOT / "tasks" / name).read_text())


def test_resolver_asks_the_pm_resolver_only_when_the_install_did_not_publish_the_venv() -> None:
    probe, publish = _tasks("resolve_venv.yml")
    command = probe["ansible.builtin.command"]
    assert "selected_venv" in command["argv"][2]
    assert command["chdir"] == "{{ hermes_agent_install_dir }}"
    assert probe["environment"]["HERMES_HOME"] == "{{ hermes_agent_hermes_home }}"
    assert probe["when"] == "hermes_runtime_venv is not defined"
    assert probe["check_mode"] is False
    assert publish["ansible.builtin.set_fact"]["hermes_agent_resolved_venv_path"] == "{{ hermes_agent_resolved_venv.stdout_lines | last }}"
    assert "hermes_agent_resolved_venv.rc == 0" in publish["when"]


def test_resolver_runs_in_each_venv_component_after_the_install_and_before_the_purge() -> None:
    main = _tasks("main.yml")
    resolver_index = next(
        i for i, task in enumerate(main)
        if task.get("ansible.builtin.import_tasks") == "resolve_venv.yml"
    )
    install_index = next(i for i, task in enumerate(main) if task.get("name") == "Install the pinned Hermes runtime")
    purge_index = next(
        i for i, task in enumerate(main)
        if task.get("ansible.builtin.import_tasks") == "nous_identity_purge.yml"
    )
    expected_tags = {"hermes_patches", "hermes_profiles_env", "hermes_crons", "hermes_delivery_probe"}
    assert all(set(task["tags"]) == expected_tags for task in _tasks("resolve_venv.yml"))
    assert install_index < resolver_index < purge_index
