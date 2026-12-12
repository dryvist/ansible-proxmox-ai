"""Operational settings must reach every Hermes store, not just the default.

A named profile's scheduled work runs under that
profile's own HERMES_HOME, and the CLI loads only the .env belonging to that
home (dotenv, override=True) before any agent code runs. A setting written to
the default store alone therefore does not apply to a profile's jobs at all —
it is not merely overridden, it is absent, and nothing about the default store
looks wrong when that happens.

The structural fix is one shared partial (templates/hermes-env-operational.j2)
included by both env templates. This module is the guard on top of it: it
renders the real templates and compares the resulting key/value sets, so it
also fails for a NEW setting added to the default template alone — which the
include cannot prevent on its own.
"""

from __future__ import annotations

import json
from typing import Any

from jinja2 import Environment, FileSystemLoader

from conftest import ROLE_ROOT
from _role_files import role_defaults


# Keys whose presence or value intentionally differs between stores. Most are
# gateway-only; API_SERVER_KEY is also granted to eval with its separate
# OpenBao value. The parity check below turns anything NOT listed here into a
# failure — so adding a key to hermes-env.j2 forces a choice: put it in the
# shared operational partial, where every store gets it, or record its scope
# here. Making that choice explicit is the whole point:
# left unmade, a setting reaches the default store's jobs and no profile's.
_STORE_SPECIFIC_KEYS = {
    # Inbound platforms, served by the long-running gateway process only.
    "WEBHOOK_ENABLED",
    "WEBHOOK_PORT",
    "WEBHOOK_SECRET",
    "API_SERVER_ENABLED",
    "API_SERVER_KEY",
    "API_SERVER_HOST",
    "API_SERVER_PORT",
    "A2A_BEARER_TOKEN",
    "A2A_PEER_TOKENS",
    "A2A_TRUSTED_PEERS",
    "A2A_HOST",
    # Slack routing ids, read by the gateway's own emitters.
    "SLACK_FIREHOSE_CHANNEL",
    "SLACK_FREE_RESPONSE_CHANNELS",
    "SLACK_HERMES_ALL_CHANNEL",
    "SLACK_HERMES_ISSUES_CHANNEL",
    "SLACK_HERMES_NOISE_CHANNEL",
    "SLACK_HERMES_SPLUNK_CHANNEL",
    # Local-embedded memory daemon: one per gateway, not one per profile.
    "HINDSIGHT_LLM_API_KEY",
    # The Browser Use CLI wiring — the profile template deliberately omits it.
    "BROWSER_USE_HOME",
    "BH_HOME",
    "BH_CHROME_PATH",
    "BU_CDP_URL",
}


def _jinja_env() -> Environment:
    # A loader, so `{% include %}` resolves out of the role's templates/ dir
    # the way Ansible's own template action resolves it.
    env = Environment(autoescape=False, loader=FileSystemLoader(ROLE_ROOT / "templates"))
    env.filters["to_json"] = json.dumps
    env.filters["bool"] = bool
    env.filters["comment"] = lambda v: f"# {v}"
    # Passthrough: this module tests operational-key parity across stores,
    # not router-key selection (test_profile_router_key_selection.py), so a
    # missing bao_apps_secrets field should render blank here, not raise.
    env.filters["mandatory"] = lambda v, msg="": v
    return env


def _env_values(rendered: str) -> dict[str, str]:
    return dict(
        line.split("=", 1)
        for line in rendered.splitlines()
        if "=" in line and not line.startswith("#")
    )


def _context() -> dict[str, Any]:
    """Role defaults with every conditional gate forced open.

    Both templates render against the SAME context, so a difference between the
    two stores can only come from the templates themselves. Every `{% if %}` is
    opened so a key added inside one is covered too — a guard that saw only the
    unconditional blocks would miss half the file.
    """
    context: dict[str, Any] = dict(role_defaults(ROLE_ROOT))
    context.update(
        ansible_managed="managed",
        hermes_agent_model_api_key="MODELKEY",
        # Empty — the mandatory filter is stubbed to a passthrough above, so
        # a missing field renders blank. Per-profile-key selection itself is
        # pinned in test_profile_router_key_selection.py, not here.
        bao_apps_secrets={},
        hermes_agent_memory_provider="hindsight",
        hermes_agent_memory_mode="local_embedded",
        hermes_agent_wiki_enabled=True,
        hermes_agent_wiki_path="/var/lib/hermes/wiki",
        hermes_agent_firecrawl_enabled=True,
        hermes_agent_webhook_enabled=True,
        hermes_agent_webhook_secret="WEBHOOKSECRET",
        hermes_agent_api_server_key="APIKEY",
        # The role default resolves this from bao_apps_secrets in Ansible; an
        # empty value keeps this parity render focused on store key presence.
        hermes_agent_eval_api_server_key="",
        hermes_agent_langfuse_enabled=True,
        hermes_agent_langfuse_public_key="pk-lf-test",
        hermes_agent_langfuse_secret_key="sk-lf-test",
        hermes_agent_langfuse_base_url="https://langfuse.example.test",
        hermes_agent_owned_mcp_slugs=[],
        hermes_agent_slack_bot_token="xoxb-x",
        hermes_agent_slack_app_token="xapp-x",
        # These outputs are set by identity-derived environment lookups in
        # Ansible. Pin rendered values here: this test checks env-template
        # parity, not the channel lookup implementation.
        hermes_agent_slack_allowed_users="U_TEST",
        hermes_agent_slack_home_channel="C_HOME",
        hermes_agent_slack_home_channel_name="hermes-private",
        hermes_agent_slack_free_response_channels="",
        hermes_agent_slack_firehose_channel="C_FIRE",
        hermes_agent_slack_hermes_all_channel="C_ALL",
        hermes_agent_slack_issues_channel="C_ISSUES",
        hermes_agent_slack_noise_channel="C_NOISE",
        hermes_agent_slack_splunk_channel="C_SPLUNK",
        hermes_agent_splunk_mcp_token="SPLUNKTOK",
        hermes_agent_zammad_api_token="ZAMTOK",
        hermes_agent_github_read_token="READTOK",
    )
    return context
