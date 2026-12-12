"""The nightly Slack noise review is an isolated read-only scheduled profile."""

from _collection_paths import hermes_role_root

from pathlib import Path

import yaml
from jinja2 import StrictUndefined
from jinja2.nativetypes import NativeEnvironment

from _role_files import role_defaults

ROOT = Path(__file__).resolve().parents[2]
ROLE = hermes_role_root("hermes_agent")
GROUP_VARS = ROOT / "inventory/group_vars/hermes_agent_group"
DEFAULTS = role_defaults(ROLE)
ROW = next(
    row for row in DEFAULTS["hermes_agent_direct_cron_jobs"]
    if row["name"] == "slack-nightly-noise-review"
)
PROFILE = next(
    profile for profile in DEFAULTS["hermes_agent_profiles"]
    if profile["name"] == "slack-nightly"
)


def _template(value, **context):
    environment = NativeEnvironment(undefined=StrictUndefined)
    environment.filters["bool"] = lambda value: (
        value if isinstance(value, bool) else str(value).lower() in {"true", "yes", "on", "1"}
    )
    return environment.from_string(str(value)).render(**context)


def _status_context(identity, bao=None, environment=None):
    group_vars = yaml.safe_load((GROUP_VARS / "96-donna-delivery.yml").read_text())
    values = {"hermes_agent_identity": identity, "hermes_agent_bao": bao or {}}
    env = NativeEnvironment(undefined=StrictUndefined)
    env.globals["lookup"] = lambda kind, name: (environment or {}).get(name, "")
    status = env.from_string(group_vars["hermes_agent_slack_status_channel"]).render(**values)
    delivery = env.from_string(group_vars["hermes_agent_slack_nightly_deliver"]).render(
        **values, hermes_agent_slack_status_channel=status
    )
    return status, delivery


def test_nightly_profile_is_locked_and_uses_only_the_read_only_slack_mcp():
    clerk = next(profile for profile in DEFAULTS["hermes_agent_profiles"]
                 if profile["name"] == "slack-clerk")

    assert PROFILE == {
        "name": "slack-nightly",
        "description": "Reviews Slack bots and automations, recommending summaries and critical items needing attention",
        "mcp": ["slack_clerk_read"],
        "locked": True,
        "feature_gate": clerk["feature_gate"],
        "soul_standalone_file": "slack-nightly.soul.md",
    }


def test_nightly_row_renders_catalog_prompt_profile_home_and_odd_utc_minute():
    assert ROW["schedule"] == "41 3 * * *"
    assert int(ROW["schedule"].split()[0]) not in {0, 15, 30, 45}
    assert ROW["prompt_var"] == "hermes_agent_slack_nightly_cron_prompt"
    assert DEFAULTS["hermes_agent_catalog_prompt_sources"][ROW["prompt_var"]] == {
        "prompt_file": "agents/prompts/hermes/slack-nightly.md"
    }
    assert ROW["identities"] == ["hermes"]
    assert _template(ROW["hermes_home"], hermes_agent_hermes_home="/fixture/hermes") == (
        "/fixture/hermes/profiles/slack-nightly"
    )
    assert _template(ROW["deliver"], hermes_agent_slack_nightly_deliver="slack:status-fixture") == (
        "slack:status-fixture"
    )


def test_nightly_row_is_disabled_without_a_status_channel():
    context = {
        "hermes_agent_slack_status_channel": "",
        "llm_router_hermes_slack_clerk_key_enabled": True,
        "hermes_agent_slack_bot_token": "fixture-bot-token",
        "hermes_agent_slack_app_token": "fixture-app-token",
    }

    assert _template(ROW["enabled"], **context) is False
    assert _status_context("hermes")[1] == "local"


def test_status_channel_prefers_hermes_openbao_then_uses_identity_scoped_env_fallback():
    assert _status_context(
        "hermes",
        bao={"SLACK_STATUS_CHANNEL": "bao-status"},
        environment={"SLACK_HERMES_STATUS_CHANNEL": "env-status"},
    ) == ("bao-status", "slack:bao-status")
    assert _status_context(
        "hermes", environment={"SLACK_HERMES_STATUS_CHANNEL": "env-status"}
    ) == ("env-status", "slack:env-status")
    assert _status_context(
        "pepper",
        bao={"SLACK_STATUS_CHANNEL": "bao-status"},
        environment={"SLACK_HERMES_STATUS_CHANNEL": "env-status"},
    ) == ("", "local")
