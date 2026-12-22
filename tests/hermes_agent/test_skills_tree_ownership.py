from __future__ import annotations

from pathlib import Path

import yaml

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def test_skill_and_profile_trees_are_reowned_to_runtime_user_before_any_copy() -> None:
    """Root-created files go back to the runtime user, file modes untouched and links not followed."""
    flow = yaml.safe_load((ROLE_ROOT / "tasks" / "skills_and_profiles.yml").read_text())
    file_task = flow[0]["ansible.builtin.file"]

    assert flow[0]["name"] == "Return the trees the installer writes to the runtime user"
    assert flow[0]["loop"] == ["skills", "profiles", "cache", "telemetry"]
    assert file_task["path"] == "{{ hermes_agent_hermes_home }}/{{ item }}"
    assert file_task["state"] == "directory"
    assert file_task["owner"] == "{{ hermes_agent_user }}"
    assert file_task["group"] == "{{ hermes_agent_user }}"
    assert file_task["recurse"] is True
    assert file_task["follow"] is False
    assert "mode" not in file_task
