"""Resolve isolated Hermes Slack home channels from the identity's own domain."""

from __future__ import annotations

from jinja2 import Environment

from _role_files import role_defaults
from conftest import ROLE_ROOT


def _resolved_home_channel_defaults(
    *, ai_agents: dict, hermes_agent_bao: dict, identity: str, env_prefix: str
) -> tuple[str, str]:
    defaults = role_defaults(ROLE_ROOT)
    environment = Environment()
    environment.globals["lookup"] = lambda kind, name: ""
    context = {
        "ai_agents": ai_agents,
        "hermes_agent_bao": hermes_agent_bao,
        "hermes_agent_env_prefix": env_prefix,
        "hermes_agent_id": identity,
    }
    home_channel = environment.from_string(
        defaults["hermes_agent_slack_home_channel"]
    ).render(**context)
    home_channel_name = environment.from_string(
        defaults["hermes_agent_slack_home_channel_name"]
    ).render(**context)
    return home_channel, home_channel_name


def test_isolated_identity_reads_home_channel_from_own_bao_domain() -> None:
    resolved = _resolved_home_channel_defaults(
        ai_agents={},
        hermes_agent_bao={
            "SLACK_PEPPER_HOME_CHANNEL": "C1HOME",
            "SLACK_PEPPER_HOME_CHANNEL_NAME": "home-room",
        },
        identity="pepper",
        env_prefix="PEPPER",
    )

    assert resolved == ("C1HOME", "home-room")


def test_roster_home_channel_takes_precedence_over_own_bao_domain() -> None:
    resolved = _resolved_home_channel_defaults(
        ai_agents={"pepper": {"slack": {"home_channel": "C1ROSTER"}}},
        hermes_agent_bao={"SLACK_PEPPER_HOME_CHANNEL": "C1HOME"},
        identity="pepper",
        env_prefix="PEPPER",
    )

    assert resolved[0] == "C1ROSTER"


def test_jarvis_home_channel_name_resolves_from_its_own_identity_view() -> None:
    resolved = _resolved_home_channel_defaults(
        ai_agents={},
        hermes_agent_bao={"SLACK_JARVIS_HOME_CHANNEL_NAME": "jarvis-all"},
        identity="jarvis",
        env_prefix="JARVIS",
    )

    assert resolved == ("", "jarvis-all")


def test_missing_home_channel_sources_render_empty() -> None:
    resolved = _resolved_home_channel_defaults(
        ai_agents={},
        hermes_agent_bao={},
        identity="pepper",
        env_prefix="PEPPER",
    )

    assert resolved == ("", "")
