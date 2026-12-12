"""Render-contract tests for opt-in Hermes native A2A support."""

from __future__ import annotations

from _collection_paths import hermes_role_root

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import yaml
from jinja2 import Environment

from _role_files import role_defaults


REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = hermes_role_root("hermes_agent")
CONFIG_TEMPLATE = (ROLE_ROOT / "templates" / "config.yaml.j2").read_text()
ENV_TEMPLATE = (ROLE_ROOT / "templates" / "hermes-env.j2").read_text()
LEGACY_SLACK_CONFIG = """platforms:
  # Slack delivery behavior: replies and cron continuations go in threads (see
  # hermes_agent_slack_reply_in_thread for why the two knobs move together).
  # These are bridged from platforms.<p> by gateway/config.py; Slack enablement
  # still comes from the SLACK_* tokens in .env, so this block only tunes behavior.
  slack:
    reply_in_thread: true
    cron_continuable_surface: thread
    gateway_restart_notification: false
    extra:
      allow_bots: "none"
"""


def _environment() -> Environment:
    environment = Environment(autoescape=False, trim_blocks=True)
    environment.filters["to_json"] = json.dumps
    environment.filters["bool"] = bool
    environment.filters["regex_replace"] = (
        lambda value, pattern, replacement: re.sub(pattern, replacement, str(value))
    )
    return environment


def _template_fragment(source: str, start: str, end: str) -> str:
    return source[source.index(start):source.index(end, source.index(start))]


def _render_config_fragment(source: str, start: str, end: str, **context: object) -> str:
    return _environment().from_string(_template_fragment(source, start, end)).render(**context)


def _gateway_fragment(**context: object) -> str:
    source = (ROLE_ROOT / "templates" / "config-gateway.yaml.j2").read_text()
    return _environment().from_string(source).render(**context)


def _peer_fragment(**context: object) -> str:
    return _render_config_fragment(
        CONFIG_TEMPLATE,
        "{% if hermes_agent_a2a_peers | length > 0 %}\na2a_agents:",
        "{% set _slack_on",
        **context,
    )


def _toolsets_fragment(**context: object) -> str:
    return _render_config_fragment(
        CONFIG_TEMPLATE,
        "platform_toolsets:",
        "{% if hermes_agent_a2a_peers | length > 0 %}\na2a_agents:",
        **context,
    )


def _slack_fragment(**context: object) -> str:
    return _render_config_fragment(
        CONFIG_TEMPLATE,
        "platforms:\n{% if _slack_on %}",
        "{% include 'config-webhook.yaml.j2' %}",
        **context,
    )


A2A_ENABLED_DEFAULT = (
    "{{ hermes_agent_id == 'hermes' or hermes_agent_a2a_inbound_token | length > 0 }}"
)


A2A_GATEWAY = {
    "hermes_agent_api_server_key": "",
    "hermes_agent_a2a_inbound_enabled": True,
    "hermes_agent_a2a_inbound_port": 9901,
    "hermes_agent_api_max_concurrent_runs": 8,
}


def _a2a_extra(profiles: list[dict]) -> dict:
    gateway = yaml.safe_load(_gateway_fragment(**A2A_GATEWAY, hermes_agent_profiles=profiles))["gateway"]
    return gateway["platforms"]["a2a"]["extra"]
