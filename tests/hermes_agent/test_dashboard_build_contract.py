"""The dashboard build uses Hermes PM's frontend toolchain."""

from pathlib import Path

import yaml


REPO = Path(__file__).resolve().parents[2]
TASKS_FILE = REPO / "roles" / "hermes_agent" / "tasks" / "dashboard_build.yml"


def test_dashboard_build_uses_hermes_managed_node_and_pnpm() -> None:
    tasks = yaml.safe_load(TASKS_FILE.read_text())
    resolve_environment = next(
        task
        for task in tasks
        if task["name"] == "Resolve the Hermes-managed dashboard build environment"
    )
    build = next(
        task
        for task in tasks
        if task["name"] == "Build the Hermes dashboard frontend bundle"
    )

    assert resolve_environment["ansible.builtin.command"]["argv"] == [
        "{{ hermes_agent_bin }}",
        "pm",
        "env",
        "pnpm",
    ]
    assert resolve_environment["environment"] == {
        "HERMES_HOME": "{{ hermes_agent_hermes_home }}"
    }
    assert resolve_environment["changed_when"] is False
    assert resolve_environment["check_mode"] is False

    command = build["ansible.builtin.command"]
    assert command["argv"] == [
        "node",
        "scripts/build/web.mjs",
        "--source",
        "{{ hermes_agent_install_dir }}",
        "--icons",
        "{{ hermes_agent_install_dir }}",
        "--out",
        "{{ hermes_agent_web_dist }}",
    ]
    assert command["chdir"] == "{{ hermes_agent_install_dir }}"
    assert build["environment"] == {
        "HERMES_HOME": "{{ hermes_agent_hermes_home }}",
        "PATH": "{{ (hermes_agent_pm_build_environment.stdout | from_json).PATH ~ ':' ~ hermes_agent_system_path }}",
    }
    assert "omit if hermes_agent_install is changed" in command["creates"]
    assert build["notify"] == "Restart hermes-dashboard"
