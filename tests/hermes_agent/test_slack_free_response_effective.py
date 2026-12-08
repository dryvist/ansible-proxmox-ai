"""Undefined Slack channel defaults remain an empty free-response list."""

from __future__ import annotations

import json

from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template
from jinja2 import Environment
from jinja2.nativetypes import NativeEnvironment
import pytest

from _pepper_identity_shared import _secret_path_filter
from _role_files import role_defaults
from conftest import ROLE_ROOT
from test_profile_router_key_selection import _base_context, _jinja_env


def _resolved_empty_channel_defaults(defaults: dict, identity: str) -> tuple[str, dict]:
    environment = Environment()
    environment.filters["dryvist.homelab.secret_path"] = _secret_path_filter()
    environment.filters["from_json"] = json.loads
    environment.globals["lookup"] = lambda kind, name: ""
    context = {
        "ai_agents": {},
        "hermes_agent_bao": {},
        "hermes_agent_env_prefix": identity.upper(),
        "hermes_agent_id": identity,
    }
    free_response = environment.from_string(
        defaults["hermes_agent_slack_free_response_channels"]
    ).render(**context).strip()
    profile_channels = json.loads(
        environment.from_string(defaults["hermes_agent_slack_profile_channels"])
        .render(**context)
        .strip()
    )
    profile_channel_lists = NativeEnvironment().from_string(
        defaults["hermes_agent_slack_profile_channel_lists"]
    ).render(hermes_agent_slack_profile_channels=profile_channels)
    return free_response, profile_channel_lists


@pytest.mark.parametrize("identity", ("hermes", "donna"))
def test_missing_channel_inputs_render_as_empty(identity: str) -> None:
    defaults = role_defaults(ROLE_ROOT)
    free_response, profile_channel_lists = _resolved_empty_channel_defaults(
        defaults, identity
    )
    context = dict(defaults)
    context.update(
        hermes_agent_id=identity,
        hermes_agent_env_prefix=identity.upper(),
        hermes_agent_slack_home_channel="",
        # These are resolved role defaults; the roster, secret, and environment
        # sources above provide no channel inputs.
        hermes_agent_slack_free_response_channels=free_response,
        hermes_agent_slack_profile_channel_lists=profile_channel_lists,
    )
    expression = trust_as_template(
        defaults["hermes_agent_slack_free_response_channels_effective"]
    )
    result = Templar(loader=DataLoader(), variables=context).template(expression)
    assert defaults["hermes_agent_profiles"]
    assert result == ""

    template_context = _base_context()
    template_context.update(
        hermes_agent_id=identity,
        hermes_agent_slack_free_response_channels_effective=result,
    )
    rendered = _jinja_env().get_template("hermes-env.j2").render(**template_context)
    assert "SLACK_FREE_RESPONSE_CHANNELS=" + result in rendered.splitlines()


@pytest.mark.parametrize(
    ("identity", "channels", "home_channel", "expected"),
    (
        ("donna", "", "C_HOME", "C_HOME"),
        ("donna", "C_A", "C_HOME", "C_A,C_HOME"),
        ("hermes", "", "C_HOME", ""),
        ("donna", "", "", ""),
    ),
)
def test_home_channel_free_response_defaults(
    identity: str, channels: str, home_channel: str, expected: str
) -> None:
    defaults = role_defaults(ROLE_ROOT)
    context = dict(defaults)
    context.update(
        hermes_agent_id=identity,
        hermes_agent_slack_free_response_channels=channels,
        hermes_agent_slack_profile_channel_lists={},
        hermes_agent_slack_home_channel=home_channel,
        hermes_agent_profiles=[],
    )
    expression = trust_as_template(
        defaults["hermes_agent_slack_free_response_channels_effective"]
    )
    result = Templar(loader=DataLoader(), variables=context).template(expression)
    assert result == expected
