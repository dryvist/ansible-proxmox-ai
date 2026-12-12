"""Each Hermes store uses ONLY its own per-profile router key.

roles/llm_router A4 (56-virtual-keys.yml) seeds one virtual key per Hermes
profile — hermes_<profile>_llm_router_key, mount `apps`, read here as
bao_apps_secrets — so a store's spend attributes to that profile.

No Hermes store uses the shared master key. A store whose own key is not
yet seeded must fail the render loudly (mandatory) rather than silently
widen onto the master key or onto a sibling store's key.
"""

from __future__ import annotations

import pytest
from jinja2 import Environment, FileSystemLoader, Undefined

from conftest import ROLE_ROOT
from _role_files import role_tasks


def _mandatory(value, msg=""):
    if isinstance(value, Undefined):
        raise ValueError(msg)
    return value


def _jinja_env() -> Environment:
    env = Environment(autoescape=False, loader=FileSystemLoader(ROLE_ROOT / "templates"))
    env.filters["comment"] = lambda v: f"# {v}"
    env.filters["bool"] = bool
    env.filters["mandatory"] = _mandatory
    return env


def _model_api_key(rendered: str) -> str:
    line = next(line for line in rendered.splitlines() if line.startswith("HERMES_AGENT_MODEL_API_KEY="))
    return line.split("=", 1)[1]


def _base_context() -> dict:
    # Every other var the two templates dereference unconditionally, so a
    # render under test doesn't fail on an unrelated undefined value. None of
    # these are exercised by the assertions below.
    return dict(
        ansible_managed="managed",
        # hermes_agent_model_api_key is itself the default store's mandatory
        # scoped key now (defaults/main/20-brain-and-slack.yml) — never the
        # master key. hermes-env.j2 just relays it.
        hermes_agent_model_api_key="sk-default-own-key",
        hermes_agent_memory_provider="hindsight",
        hermes_agent_memory_mode="local_external",
        hermes_agent_wiki_enabled=False,
        hermes_agent_firecrawl_enabled=False,
        hermes_agent_webhook_enabled=False,
        hermes_agent_api_server_key="",
        hermes_agent_slack_bot_token="",
        hermes_agent_slack_app_token="",
        hermes_agent_slack_allowed_users="",
        hermes_agent_slack_home_channel="",
        hermes_agent_slack_home_channel_name="",
        hermes_agent_splunk_mcp_url="",
        hermes_agent_splunk_mcp_token="",
        hermes_agent_zammad_url="",
        hermes_agent_zammad_api_token="",
        hermes_agent_github_read_token="",
    )
