"""Locked profile render invariants split from the profile roster contract."""

import re

import pytest
import yaml

from test_locked_profile_contract import _locked, _render_locked_config


@pytest.mark.parametrize("profile", _locked(), ids=lambda p: p["name"])
def test_locked_profile_config_keeps_one_tools_block_under_live_limits(profile):
    # Hermes rejects a config that repeats a key, and the profile then has no model provider.
    limits = {
        "tool_output": {"max_bytes": 20000},
        "tools": {"tool_search": {"listing_max_tokens": 1500, "defer": True}},
        "delegation": {"max_summary_chars": 4000},
    }
    rendered = _render_locked_config(profile, limits)

    top_level = re.findall(r"^([A-Za-z_][\w-]*):", rendered, re.M)
    assert sorted(top_level) == sorted(set(top_level))
    assert yaml.safe_load(rendered)["tools"] == {"tool_search": {"enabled": "off"}}


@pytest.mark.parametrize("profile", _locked(), ids=lambda p: p["name"])
def test_locked_profile_config_renders_only_its_own_platform_hints(profile):
    # Hermes reads platform_hints.<platform>.replace in place of its default hint for that platform.
    rendered = yaml.safe_load(_render_locked_config(profile))

    assert rendered.get("platform_hints") == profile.get("platform_hints")


def test_youtrack_clerk_replaces_the_a2a_hint_with_the_clerk_hint():
    clerk = next(p for p in _locked() if p["name"] == "youtrack-clerk")

    assert clerk["platform_hints"] == {"a2a": {"replace": "{{ hermes_agent_clerk_a2a_platform_hint }}"}}
