"""The default profile's SOUL.md ends with the agent's roster name."""

from pathlib import Path

import yaml

from _role_files import role_defaults

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
TASKS = ROLE / "tasks"


def _tasks(items):
    for item in items or []:
        yield item
        for key in ("block", "rescue", "always"):
            yield from _tasks(item.get(key))


def test_the_default_soul_ends_with_the_roster_name_and_the_guard_checks_the_same_bytes():
    defaults = role_defaults(ROLE)
    assert "hermes_agent_display_name" in defaults["hermes_agent_soul_identity"]
    content = defaults["hermes_agent_soul_default_content"]
    assert content.index("hermes_agent_soul_composition") < content.index("hermes_agent_soul_identity")
    deploy = next(t for t in _tasks(yaml.safe_load((TASKS / "config_and_content.yml").read_text()))
                  if t.get("name", "").startswith("Deploy the Hermes SOUL.md"))
    assert deploy["ansible.builtin.copy"]["content"] == "{{ hermes_agent_soul_default_content }}"
    assert "hermes_agent_soul_default_content" in (TASKS / "source_guard_check_file.yml").read_text()
