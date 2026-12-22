"""Which memory bank each Hermes profile reads and writes."""

from __future__ import annotations

from pathlib import Path

import yaml
from jinja2 import Environment

from _role_files import role_defaults

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE = REPO_ROOT / "roles" / "hermes_agent"
DEFAULTS = role_defaults(ROLE)


def _splunk_bank(agent_id: str, owners: dict) -> str:
    expression = DEFAULTS["hermes_agent_splunk_memory_bank_id"]
    return (
        Environment()
        .from_string(expression)
        .render(hermes_agent_id=agent_id, hermes_agent_memory_bank_id=agent_id, ai_agent_owner=owners)
        .strip()
    )


def test_splunk_bank_is_the_agent_bank_on_the_owner_and_dedicated_elsewhere() -> None:
    owners = {"splunk": "splunk-owner"}
    assert _splunk_bank("splunk-owner", owners) == "splunk-owner"
    assert _splunk_bank("hermes", owners) == "hermes-splunk"
    assert _splunk_bank("hermes", {}) == "hermes-splunk"


def test_only_the_dedicated_profiles_set_a_bank_and_the_config_task_passes_it() -> None:
    profiles = {p["name"]: p for p in DEFAULTS["hermes_agent_profiles"]}
    assert profiles["splunk-admin"]["memory_bank_id"] == "{{ hermes_agent_splunk_memory_bank_id }}"
    assert profiles["homelab-admin"]["memory_bank_id"] == "{{ hermes_agent_memory_bank_id ~ '-homelab-admin' }}"
    assert profiles["github-maint"]["memory_bank_id"] == "{{ hermes_agent_memory_bank_id ~ '-github-maint' }}"
    assert profiles["orchestrator"]["memory_bank_id"] == "{{ hermes_agent_memory_bank_id ~ '-orchestrator' }}"
    assert profiles["zammad-ops"]["memory_bank_id"] == "{{ hermes_agent_memory_bank_id ~ '-zammad-ops' }}"
    assert profiles["slack-clerk"]["memory_bank_id"] == "{{ hermes_agent_memory_bank_id ~ '-slack-clerk' }}"
    vikunja = {"vikunja-pm", "vikunja-clerk", "vikunja-clerk-workstation", "vikunja-clerk-hermes",
               "vikunja-clerk-pepper", "vikunja-clerk-jobs", "vikunja-triage", "vikunja-nightly", "vikunja-windows"}
    assert all(profiles[name]["memory_bank_id"] == "{{ hermes_agent_vikunja_memory_bank_id }}" for name in vikunja)
    # The trusted tracker profiles keep conventions in a bank: the Vikunja ones share one,
    # the others own one; untrusted, inbox, openhands and acceptance profiles have none.
    dedicated = {"splunk-admin", "homelab-admin", "github-maint", "orchestrator", "vikunja-pm",
                 "ansible-code",
                 "zammad-ops", "vikunja-clerk", "youtrack-clerk", "zammad-clerk", "slack-clerk",
                 "vikunja-clerk-workstation", "vikunja-clerk-hermes", "vikunja-clerk-pepper",
                 "vikunja-clerk-jobs", "vikunja-triage", "vikunja-nightly", "vikunja-windows"}
    assert all("memory_bank_id" not in p for name, p in profiles.items() if name not in dedicated)
    assert "memory_bank_id" not in profiles["vikunja-clerk-openhands"]

    tasks = yaml.safe_load((ROLE / "tasks" / "profiles.yml").read_text())
    task = next(t for t in tasks if str(t.get("name", "")).startswith("Deploy the hindsight provider config"))
    assert task["vars"]["hermes_agent_profile_memory_bank_id"] == (
        "{{ item.memory_bank_id | default(hermes_agent_memory_bank_id) }}"
    )


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
