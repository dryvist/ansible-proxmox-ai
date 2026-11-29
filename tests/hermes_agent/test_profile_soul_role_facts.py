"""A locked profile's role facts reach its SOUL.md, which the API server reads."""
from __future__ import annotations

from pathlib import Path

import yaml
from jinja2 import Environment

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
ENV = Environment()
ENV.filters["bool"] = lambda v: v if isinstance(v, bool) else str(v).strip().lower() in {"1", "true", "yes", "on"}


def _soul_vars() -> dict:
    tasks = yaml.safe_load((ROLE / "tasks" / "profiles.yml").read_text())
    task = next(t for t in tasks if str(t.get("name", "")).startswith("Render the pinned SOUL.md"))
    assert "hermes_agent_soul_role_facts_suffix" in task["ansible.builtin.set_fact"]["_hermes_agent_soul_render"]
    return task["vars"]


def _suffix(item: dict, facts_map: object = None) -> str:
    v = _soul_vars()
    ctx = {"item": item}
    if facts_map is not None:
        ctx["hermes_agent_profile_role_facts"] = facts_map
    ctx["hermes_agent_soul_role_facts"] = ENV.from_string(v["hermes_agent_soul_role_facts"]).render(**ctx)
    # The folded scalar renders as one string; Ansible would keep the leading newlines the same way.
    return ENV.from_string(v["hermes_agent_soul_role_facts_suffix"].strip()).render(**ctx)


def test_locked_profile_gets_its_role_facts_from_the_map() -> None:
    facts = {"vikunja-clerk-inbox": "Role facts.\nInbox project: Inbox (id 40)."}
    out = _suffix({"name": "vikunja-clerk-inbox", "locked": True}, facts)
    assert out == "\n\nRole facts.\nInbox project: Inbox (id 40).\n"


def test_row_facts_win_and_unlocked_or_empty_add_nothing() -> None:
    facts = {"p": "From the map."}
    assert "From the row." in _suffix({"name": "p", "locked": True, "role_facts": "From the row."}, facts)
    assert _suffix({"name": "p", "locked": False}, facts) == ""
    assert _suffix({"name": "other", "locked": True}, facts) == ""
    assert _suffix({"name": "p", "locked": True}) == ""


def test_profile_soul_is_a_gateway_restart_input() -> None:
    tasks = yaml.safe_load((ROLE / "tasks" / "finalize.yml").read_text())
    stat = next(t for t in tasks if t["name"] == "Stat the profile input files the gateway serves")
    assert "'SOUL.md'" in stat["loop"]
