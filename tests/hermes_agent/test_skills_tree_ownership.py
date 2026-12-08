from __future__ import annotations

from pathlib import Path

import yaml

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def test_skill_tree_is_reowned_to_runtime_user_before_any_skill_copy() -> None:
    """Root-created category directories go back to the runtime user, file modes untouched."""
    flow = yaml.safe_load((ROLE_ROOT / "tasks" / "skills_and_profiles.yml").read_text())
    file_task = flow[0]["ansible.builtin.file"]

    assert flow[0]["name"] == "Return the bundled skill tree to the runtime user"
    assert file_task["path"] == "{{ hermes_agent_hermes_home }}/skills"
    assert file_task["state"] == "directory"
    assert file_task["owner"] == "{{ hermes_agent_user }}"
    assert file_task["group"] == "{{ hermes_agent_user }}"
    assert file_task["recurse"] is True
    assert "mode" not in file_task
