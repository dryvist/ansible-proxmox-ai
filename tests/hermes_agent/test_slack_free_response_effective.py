"""Undefined Slack channel defaults remain an empty free-response list."""

from __future__ import annotations

import json

from ansible.parsing.dataloader import DataLoader
from ansible.plugins.loader import init_plugin_loader
from ansible.template import Templar, trust_as_template
from jinja2 import Environment
from jinja2.nativetypes import NativeEnvironment
import pytest
import yaml

from _pepper_identity_shared import _secret_path_filter
from _role_files import role_defaults, role_tasks
from conftest import ROLE_ROOT
from test_a2a_config import _slack_fragment
from test_profile_router_key_selection import _base_context, _jinja_env

init_plugin_loader()  # A filter of a collection resolves only after this.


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


@pytest.mark.parametrize("identity", ("hermes", "donna", "jarvis"))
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
        ("donna", "", "C_HOME", ""),
        ("donna", "C_A", "C_HOME", "C_A"),
        ("hermes", "", "C_HOME", ""),
        ("donna", "", "", ""),
    ),
)
def test_home_channel_is_not_a_per_identity_free_response_override(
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


def test_identity_prefix_channels_are_free_response_except_loop_guard_suffixes() -> None:
    defaults = role_defaults(ROLE_ROOT)
    names = (
        "alpha",
        "alpha-all",
        "alpha-ops",
        "alphax",
        "beta-all",
        "other",
        "alpha-alerts",
        "alpha-critical-alerts",
        "alpha-noise",
    )
    channels = [{"id": f"fixture-{name}", "name": name} for name in names]
    expression = defaults["hermes_agent_slack_free_response_prefix_channels"]

    alpha = NativeEnvironment().from_string(expression).render(
        hermes_agent_id="alpha",
        hermes_agent_slack_workspace_channels=channels,
        hermes_agent_slack_free_response_exclude_suffixes=(
            defaults["hermes_agent_slack_free_response_exclude_suffixes"]
        ),
    )
    assert alpha == {
        "channel_ids": ["fixture-alpha", "fixture-alpha-all", "fixture-alpha-ops"],
        "excluded_channel_ids": [
            "fixture-alpha-alerts",
            "fixture-alpha-critical-alerts",
            "fixture-alpha-noise",
        ],
    }

    beta = NativeEnvironment().from_string(expression).render(
        hermes_agent_id="beta",
        hermes_agent_slack_workspace_channels=channels,
        hermes_agent_slack_free_response_exclude_suffixes=(
            defaults["hermes_agent_slack_free_response_exclude_suffixes"]
        ),
    )
    assert beta == {
        "channel_ids": ["fixture-beta-all"],
        "excluded_channel_ids": [],
    }

    merged = NativeEnvironment().from_string(
        defaults["hermes_agent_slack_free_response_channels_merged"]
    ).render(
        hermes_agent_community_channel="",
        hermes_agent_slack_free_response_channels_effective=(
            "configured-id,fixture-alpha-noise"
        ),
        hermes_agent_slack_free_response_prefix_channels=alpha,
    )
    assert merged == "configured-id,fixture-alpha,fixture-alpha-all,fixture-alpha-ops"

    env_template = (ROLE_ROOT / "templates" / "hermes-env.j2").read_text()
    assert "SLACK_REACTIONS=" not in env_template

    channel_list_tasks = [
        task for task in role_tasks(ROLE_ROOT)
        if task.get("name") == "List public and private Slack conversations"
    ]
    assert len(channel_list_tasks) == 1
    channel_list_uri = channel_list_tasks[0]["ansible.builtin.uri"]
    assert "conversations.list" in channel_list_uri["url"]
    assert "public_channel%2Cprivate_channel" in channel_list_uri["url"]
    assert "limit=1000" in channel_list_uri["url"]
    assert channel_list_tasks[0]["no_log"] is True


def test_community_channel_is_excluded_from_every_identity_free_response_list() -> None:
    defaults = role_defaults(ROLE_ROOT)
    expression = defaults["hermes_agent_slack_free_response_channels_merged"]
    community_channel = "community-channel-value"

    for identity in ("alpha", "beta"):
        merged = NativeEnvironment().from_string(expression).render(
            hermes_agent_community_channel=community_channel,
            hermes_agent_slack_free_response_channels_effective=(
                f"{community_channel},configured-channel"
            ),
            hermes_agent_slack_free_response_prefix_channels={
                "channel_ids": [community_channel, f"{identity}-channel"],
                "excluded_channel_ids": [],
            },
        )

        assert merged == f"configured-channel,{identity}-channel"


def test_prefix_channel_belongs_to_the_longest_matching_agent_name() -> None:
    defaults = role_defaults(ROLE_ROOT)
    names = ("alpha-all", "alpha-beta", "alpha-beta-all")
    channels = [{"id": f"fixture-{name}", "name": name} for name in names]
    expression = defaults["hermes_agent_slack_free_response_prefix_channels"]
    roster = {"alpha": {}, "alpha-beta": {}}
    suffixes = defaults["hermes_agent_slack_free_response_exclude_suffixes"]

    def owned(agent: str) -> list[str]:
        return NativeEnvironment().from_string(expression).render(
            hermes_agent_id=agent,
            ai_agents=roster,
            hermes_agent_slack_workspace_channels=channels,
            hermes_agent_slack_free_response_exclude_suffixes=suffixes,
        )["channel_ids"]

    assert owned("alpha") == ["fixture-alpha-all"]
    assert owned("alpha-beta") == ["fixture-alpha-beta", "fixture-alpha-beta-all"]


def test_slack_channel_lookup_never_escalates_on_the_controller() -> None:
    # The play sets ansible_become as a connection var, which outranks the
    # task keyword; a controller task that keeps it waits on sudo and fails.
    lookup = next(
        task
        for task in role_tasks(ROLE_ROOT)
        if task.get("name") == "List public and private Slack conversations"
    )

    assert lookup["delegate_to"] == "localhost"
    assert lookup["become"] is False
    assert lookup["vars"]["ansible_become"] is False


@pytest.mark.parametrize("channels", [[], ["CLISTONE", "CLISTTWO"]])
def test_list_channels_answer_without_a_mention_and_carry_the_list_prompt(channels: list) -> None:
    defaults = role_defaults(ROLE_ROOT)
    prompt = "Answer: the session has it."
    names = ("list_ids", "channel_overrides", "free_response_channels_merged")
    templar = Templar(loader=DataLoader(), variables={
        **{f"hermes_agent_slack_{name}": trust_as_template(defaults[f"hermes_agent_slack_{name}"]) for name in names},
        "hermes_agent_bao": {"SLACK_HERMES_LIST_CHANNELS": ", ".join(channels)} if channels else {},
        "hermes_agent_id": "hermes",
        "hermes_agent_slack_list_prompt": prompt,
        "hermes_agent_slack_free_response_channels_effective": "CHOME",
        "hermes_agent_slack_free_response_prefix_channels": {"channel_ids": [], "excluded_channel_ids": []},
    })
    merged, overrides = (
        templar.template(trust_as_template("{{ hermes_agent_slack_%s }}" % name))
        for name in ("free_response_channels_merged", "channel_overrides")
    )
    assert merged == ",".join(["CHOME", *channels])

    slack = yaml.safe_load(
        _slack_fragment(
            _slack_on=True,
            hermes_agent_slack_channel_overrides=overrides,
            hermes_agent_slack_rich_blocks=False,
            hermes_agent_slack_reaction_triggers=False,
            hermes_agent_slack_reply_in_thread=True,
        )
    )["platforms"]["slack"]
    assert slack.get("channel_overrides", {}) == {channel: {"system_prompt": prompt} for channel in channels}
