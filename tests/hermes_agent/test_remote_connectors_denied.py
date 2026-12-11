"""The remote connector toolset sits on the global deny floor alone: every named allowlist, profile row and cron row stays clear of it, and the rendered profiles inherit the floor."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import yaml

from test_profile_contract import ROLE_ROOT, _defaults, _jinja_env, _regular_profiles
from test_homeassistant_plugin_contract import _profile_context

TOOLSET = "connections"

# The allowlists a run's toolset list may be widened with. None of them may
# name what the global floor denies — assert_curriculum_and_policy.yml fails
# the converge on an overlap; this file fails CI on the connector toolset.
NAMED_ALLOWLISTS = (
    "hermes_agent_api_server_toolsets",
    "hermes_agent_cron_toolsets",
    "hermes_agent_pepper_research_toolsets",
    "hermes_agent_github_route_toolsets",
    "hermes_agent_profile_toolsets_open",
)

# The keys a cron row (enabled_toolsets) or a profile row (enable_toolsets,
# plus the per-platform toolsets additions) carries its toolset list under.
# The defaults files are walked rather than rows named, so a new row is
# covered with no edit here.
ROW_TOOLSET_KEYS = ("enabled_toolsets", "enable_toolsets", "toolsets")


def _walk(node: Any) -> Iterator[Any]:
    yield node
    if isinstance(node, dict):
        for value in node.values():
            yield from _walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from _walk(value)


def _denies(value: Any, where: str) -> None:
    if isinstance(value, list):
        assert TOOLSET not in value, where
    elif isinstance(value, str):
        # An unrendered Jinja string: its expression may concatenate allowlists
        # the named-variable checks cover, but the literal must not ride along.
        assert TOOLSET not in value, where
    else:
        raise AssertionError(f"{where}: unexpected toolset value {value!r}")


def test_connections_is_on_the_global_deny_floor() -> None:
    assert TOOLSET in _defaults()["hermes_agent_disabled_toolsets"]


def test_no_allowlist_or_row_grants_connections() -> None:
    defaults = _defaults()
    for name in NAMED_ALLOWLISTS:
        _denies(defaults[name], name)
    for path in sorted((ROLE_ROOT / "defaults" / "main").glob("*.yml")):
        for node in _walk(yaml.safe_load(path.read_text()) or {}):
            if not isinstance(node, dict):
                continue
            for key in ROW_TOOLSET_KEYS:
                if key not in node:
                    continue
                value = node[key]
                if isinstance(value, dict):
                    for platform, additions in value.items():
                        _denies(additions, f"{path.name}: {key}.{platform}")
                else:
                    _denies(value, f"{path.name}: {key}")


def test_rendered_profile_config_carries_the_floor() -> None:
    template = _jinja_env().get_template("config-profile.yaml.j2")
    profile = _regular_profiles()[0]
    context = _profile_context(False)
    parsed = yaml.safe_load(template.render(hermes_agent_profile=profile, **context))
    assert TOOLSET in parsed["agent"]["disabled_toolsets"]
