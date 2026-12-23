"""Clerk profiles get a shorter agent loop than sweeping profiles."""

from __future__ import annotations

import yaml

from test_profile_contract import _defaults
from test_vikunja_agent_profile_config import _render_profile


def _max_turns(name: str) -> int:
    profile = next(p for p in _defaults()["hermes_agent_profiles"] if p["name"] == name)
    return yaml.safe_load(_render_profile(profile))["agent"]["max_turns"]


def test_clerk_profiles_use_the_clerk_turn_cap() -> None:
    defaults = _defaults()
    clerk_cap = defaults["hermes_agent_clerk_max_turns"]
    assert clerk_cap < defaults["hermes_agent_max_turns"]
    clerks = [
        p["name"]
        for p in defaults["hermes_agent_profiles"]
        if p["name"].endswith("-clerk") or "-clerk-" in p["name"]
    ]
    assert {"youtrack-clerk", "vikunja-clerk", "zammad-clerk", "vikunja-clerk-inbox"} <= set(clerks)
    for name in clerks:
        assert _max_turns(name) == clerk_cap, name


def test_sweeping_and_open_profiles_keep_the_fleet_turn_cap() -> None:
    fleet_cap = _defaults()["hermes_agent_max_turns"]
    for name in ("vikunja-triage", "vikunja-nightly", "vikunja-windows", "splunk-admin"):
        assert _max_turns(name) == fleet_cap, name


def test_the_web_reader_gets_one_tool_round() -> None:
    """The page's text arrives after the only round, so it can cause no further tool call."""
    assert _max_turns("web-reader") == 1
