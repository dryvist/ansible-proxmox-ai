"""Locked profile facts, router tool servers, and prompt manifest tool lists."""
from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

from _shell_harness_shared import render
from test_profile_contract import _RENDER_CONTEXT, ROLE_ROOT, _defaults, _jinja_env
from test_crawl4ai_mcp_entry import _config, _mcp_servers, _render_config


REPO_ROOT = Path(__file__).resolve().parents[2]


def _mcp_fragment(profile: dict, manifest_entry: dict, **overrides: object) -> dict:
    fragment = (
        REPO_ROOT / "roles/hermes_agent/templates/config-profile-mcp.yaml.j2"
    ).read_text(encoding="utf-8")
    context = {
        "hermes_agent_profile": profile,
        # The parent template sets this flag before including the MCP fragment.
        "_profile_locked": bool(profile.get("locked", False)),
        "_tracker_bank_tools_on": False,
        "_tracker_bank_toolset_allowlist": [],
        "hermes_agent_profile_prompt_manifest_by_soul": {
            profile["soul_standalone_file"]: manifest_entry,
        },
        "hermes_agent_splunk_access": False,
        "hermes_agent_splunk_mcp_enabled": False,
        "hermes_agent_docs_mcp_enabled": False,
        "hermes_agent_grep_mcp_enabled": False,
        "hermes_agent_vikunja_mcp_enabled": False,
        "hermes_agent_vikunja_bridge_token": "",
        "hermes_agent_vikunja_mcp_url": "https://mcp.example.invalid/vikunja",
        "hermes_agent_vikunja_mcp_api_url": "https://vikunja.example.invalid/api/v1",
        "hermes_agent_vikunja_mcp_command": "/usr/bin/npx",
        "hermes_agent_vikunja_mcp_package": "@democratize-technology/vikunja-mcp",
        "hermes_agent_vikunja_mcp_version": "0.2.0",
        "hermes_agent_node_prefix": "/opt/node",
        "hermes_agent_crawl4ai_mcp_enabled": False,
        "hermes_agent_router_zammad_mcp_enabled": False,
        "hermes_agent_nautobot_mcp_enabled": False,
        "hermes_agent_owned_mcp_slugs": [],
        "hermes_agent_mcp_tool_timeout_seconds": 10,
        "hermes_agent_mcp_lazy": False,
        "hermes_agent_mcp_connect_timeout": 20,
        "hermes_agent_model_base_url": "fixture-router/v1",
    }
    context.update(overrides)
    context["hermes_agent_vikunja_mcp_available"] = bool(
        context["hermes_agent_vikunja_mcp_enabled"]
        or context["hermes_agent_vikunja_bridge_token"]
    )
    # The parent imports this module before including the MCP fragment.
    context["mcp"] = _jinja_env().get_template("config-mcp-common.yaml.j2").make_module(context)
    environment = _jinja_env()
    environment.filters["regex_replace"] = lambda value, pattern, replacement="": re.sub(
        pattern, replacement, value
    )
    rendered = environment.from_string(fragment).render(**context)
    return yaml.safe_load(rendered) or {}


def _render_profile(profile: dict, manifest_by_soul: dict | None = None, **extra: object) -> str:
    defaults = _defaults()
    context = {
        **defaults,
        **_RENDER_CONTEXT,
        "hermes_agent_model_base_url": "https://router.example.invalid/v1",
        "hermes_agent_profile": profile,
        "hermes_agent_profile_prompt_manifest_by_soul": manifest_by_soul or {},
        "hermes_agent_disabled_toolsets": defaults["hermes_agent_disabled_toolsets"],
        "hermes_agent_cron_toolsets": defaults["hermes_agent_api_server_toolsets"],
        "hermes_agent_context_limits": {},
        "hermes_agent_auxiliary_tasks": defaults["hermes_agent_auxiliary_tasks"],
        "hermes_agent_kanban_goal_mode": False,
        "hermes_agent_crawl4ai_mcp_enabled": False,
        "hermes_agent_router_zammad_mcp_enabled": True,
        "hermes_agent_langfuse_enabled": False,
        **extra,
    }
    return _jinja_env().get_template("config-profile.yaml.j2").render(**context)


def test_profile_tool_list_uses_manifest_and_preserves_no_field_behavior() -> None:
    profile = {
        "name": "vikunja-clerk-workstation",
        "description": "fixture",
        "locked": True,
        "mcp": ["vikunja_workstation"],
        "soul_standalone_file": "vikunja-clerk.soul.md",
    }
    with_tools = _mcp_fragment(
        profile,
        {"tools": ["read_task", "create_task"], "write_tools": ["create_task"]},
    )
    server = with_tools["mcp_servers"]["vikunja_workstation"]
    # The router's /mcp endpoint exposes each tool as `<server id>-<tool>`.
    assert server["tools"]["include"] == [
        "vikunja_workstation-read_task",
        "vikunja_workstation-create_task",
    ]

    without_tools = _mcp_fragment(profile, {"sha256": "fixture-digest"})
    server = without_tools["mcp_servers"]["vikunja_workstation"]
    assert "tools" not in server


def test_locked_profile_role_facts_render_as_one_system_prompt_string() -> None:
    profile = {
        "name": "vikunja-clerk-workstation",
        "description": "fixture",
        "locked": True,
        "mcp": ["vikunja_workstation"],
        "role_facts": "You act as the workstation role.",
    }
    rendered = yaml.safe_load(_render_profile(profile))
    assert rendered["agent"]["system_prompt"] == profile["role_facts"]

    without_facts = dict(profile)
    without_facts.pop("role_facts")
    rendered = yaml.safe_load(_render_profile(without_facts))
    assert "system_prompt" not in rendered["agent"]


def test_role_facts_come_from_the_run_time_map_by_profile_name() -> None:
    profile = {
        "name": "vikunja-triage",
        "description": "fixture",
        "locked": True,
        "mcp": ["vikunja_triage"],
    }
    facts = {"vikunja-triage": "Your inbox project is Fixture inbox.", "other": "Not yours."}
    rendered = yaml.safe_load(_render_profile(profile, hermes_agent_profile_role_facts=facts))
    assert rendered["agent"]["system_prompt"] == facts["vikunja-triage"]

    own = dict(profile, role_facts="The row's own facts.")
    rendered = yaml.safe_load(_render_profile(own, hermes_agent_profile_role_facts=facts))
    assert rendered["agent"]["system_prompt"] == "The row's own facts."

    rendered = yaml.safe_load(_render_profile(dict(profile, locked=False), hermes_agent_profile_role_facts=facts))
    assert "system_prompt" not in rendered["agent"]


def test_locked_profiles_always_get_their_router_server() -> None:
    locked = {
        "name": "vikunja-clerk-workstation",
        "description": "fixture",
        "locked": True,
        "mcp": ["vikunja_workstation"],
        "soul_standalone_file": "vikunja-clerk.soul.md",
    }
    locked_servers = _mcp_fragment(locked, {})["mcp_servers"]
    assert locked_servers["vikunja_workstation"]["headers"]["x-mcp-servers"] == "vikunja_workstation"

    unlocked = dict(locked, locked=False)
    unlocked_servers = _mcp_fragment(unlocked, {}).get("mcp_servers", {})
    assert "vikunja_workstation" not in unlocked_servers


def test_locked_defaults_without_manifest_tools_render_no_prompt_or_include() -> None:
    locked_profiles = [p for p in _defaults()["hermes_agent_profiles"] if p.get("locked")]
    assert locked_profiles
    for profile in locked_profiles:
        rendered = _render_profile(profile, {})
        assert "system_prompt:" not in rendered
        assert "include:" not in rendered


def test_locked_profile_guard_allows_role_facts() -> None:
    guard = yaml.safe_load((ROLE_ROOT / "tasks/assert-locked-profile.yml").read_text())
    allowed_keys = guard[0]["ansible.builtin.assert"]["that"]
    difference = next(rule for rule in allowed_keys if "difference(" in rule)
    assert "'role_facts'" in difference


@pytest.mark.parametrize(("identity", "token"), [("donna", "donna-token"), ("hermes", "")])
def test_vikunja_mcp_uses_identity_stdio_or_keeps_gateway(identity: str, token: str) -> None:
    overrides = {
        "hermes_agent_id": identity,
        "hermes_agent_vikunja_bridge_token": token,
        "hermes_agent_vikunja_mcp_api_url": "https://vikunja.example.invalid/api/v1",
        "hermes_agent_vikunja_mcp_command": "/opt/node-v26.14.0/bin/npx",
    }
    server = _mcp_servers(_render_config(_config(**overrides)))["vikunja"]
    if token:
        assert server["command"] == "/opt/node-v26.14.0/bin/npx"
        assert server["args"] == ["-y", "@democratize-technology/vikunja-mcp@0.2.0"]
        assert server["env"]["VIKUNJA_API_TOKEN"] == "${VIKUNJA_API_TOKEN}"
        assert server["env"]["VIKUNJA_URL"] == "https://vikunja.example.invalid/api/v1"
        assert "url" not in server
    else:
        assert server["url"] == _RENDER_CONTEXT["hermes_agent_vikunja_mcp_url"]
        assert "command" not in server

    env_source = (ROLE_ROOT / "templates/hermes-env.j2").read_text()
    assert "VIKUNJA_API_TOKEN=" + "{{ hermes_agent_vikunja_bridge_token }}" in env_source


def test_vikunja_profile_server_requires_a_credential_or_the_gateway_route() -> None:
    profile = {
        "name": "vikunja-user",
        "description": "fixture",
        "mcp": ["vikunja"],
        "soul_standalone_file": "vikunja-user.soul.md",
    }

    # The URL branch is a keyless gateway route; keep it when the route is enabled.
    gateway = _mcp_fragment(
        profile, {}, hermes_agent_vikunja_mcp_enabled=True
    )["mcp_servers"]["vikunja"]
    assert gateway["url"] == "https://mcp.example.invalid/vikunja"
    assert "command" not in gateway

    identity = _mcp_fragment(
        profile,
        {},
        hermes_agent_vikunja_bridge_token="agent-token",
        hermes_agent_vikunja_mcp_enabled=False,
    )["mcp_servers"]["vikunja"]
    assert identity["command"] == "/usr/bin/npx"
    assert "url" not in identity

    unavailable = _mcp_fragment(
        profile, {}, hermes_agent_vikunja_mcp_enabled=False
    )
    assert "mcp_servers" not in unavailable


def test_a_profile_loses_exactly_the_toolsets_its_row_disables() -> None:
    profiles = {profile["name"]: profile for profile in _defaults()["hermes_agent_profiles"]}

    def denied(name: str) -> set[str]:
        return set(yaml.safe_load(_render_profile(profiles[name]))["agent"]["disabled_toolsets"])

    # zammad-ops reaches its API from the shell, so its row disables nothing.
    assert denied("vikunja-pm") - denied("zammad-ops") == {
        "terminal", "code_execution", "browser", "cronjob",
    }
