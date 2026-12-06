"""Per-profile tool tiers for the Slack MCP server."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tests" / "hermes_agent"))
from _shell_harness_shared import defaults_of, render  # noqa: E402

ROUTER = defaults_of("llm_router")
HERMES = defaults_of("hermes_agent")
READ_TOOLS = ["conversations_history", "conversations_replies"]
POST_TOOLS = [*READ_TOOLS, "conversations_add_message"]
VARIANT_MCP = {
    "slack-clerk-workstation": "slack_clerk_post",
    "slack-clerk-hermes": "slack_clerk_post",
    "slack-clerk-jobs": "slack_clerk_post",
    "slack-clerk-pepper": "slack_clerk_read",
    "slack-clerk-openhands": "slack_clerk_read",
}
PROFILE_MCP = {"slack-clerk": "slack_clerk_read", **VARIANT_MCP}


def _tiers() -> list[dict]:
    value = ROUTER["llm_router_slack_clerk_app_tiers"]
    if isinstance(value, str):
        value = yaml.safe_load(render(value, dict(ROUTER)))
    return value


def _profiles(key_enabled: bool, variants_enabled: bool) -> list[dict]:
    enabled_gates = {
        "llm_router_hermes_slack_clerk_key_enabled": key_enabled,
        "llm_router_hermes_slack_clerk_variants_enabled": variants_enabled,
    }
    return [
        profile
        for profile in HERMES["hermes_agent_profiles"]
        if not profile.get("feature_gate") or enabled_gates.get(profile["feature_gate"], False)
    ]


def _matrix(key_enabled: bool, variants_enabled: bool) -> tuple[list[dict], dict]:
    context = dict(ROUTER)
    context.update(
        {
            "llm_router_hermes_vikunja_clerk_variants_enabled": False,
            "llm_router_hermes_slack_clerk_key_enabled": key_enabled,
            "llm_router_hermes_slack_clerk_variants_enabled": variants_enabled,
            "llm_router_slack_clerk_app_tiers": _tiers(),
            "hermes_agent_profiles": _profiles(key_enabled, variants_enabled),
            "ai_agents": {},
            "openbao_secrets_by_domain": {
                "app-agent-slack-clerk-read": {"SLACK_CLERK_BOT_TOKEN": "read-token-placeholder"},
                "app-agent-slack-clerk-post": {"SLACK_CLERK_BOT_TOKEN": "post-token-placeholder"},
            },
            "bao_local_llm_secrets": {},
            "llm_router_slack_clerk_post_channels": "channel-placeholder-one,channel-placeholder-two",
        }
    )
    apps = dict(context["llm_router_app_agent_apps"])
    apps["slack-native"] = {
        **apps["slack-native"],
        "url": context["llm_router_slack_clerk_post_channels"],
    }
    context["llm_router_app_agent_apps"] = apps
    matrix = yaml.safe_load(render(context["_llm_router_app_agent_matrix"], context))
    context["_llm_router_app_agent_matrix"] = matrix
    return matrix, context


def _servers(context: dict) -> dict:
    context.update(
        {
            "llm_router_mcp_zammad_server_id": "zammad",
            "llm_router_mcp_zammad_command": "/usr/bin/zammad-mcp",
            "llm_router_mcp_zammad_args": [],
            "llm_router_mcp_zammad_allowed_tools": [],
            "llm_router_mcp_slack_enabled": False,
            "llm_router_mcp_next_ai_drawio_enabled": False,
            "llm_router_hermes_vikunja_clerk_variants_enabled": False,
            "ansible_managed": "managed by Ansible",
        }
    )
    template = (REPO_ROOT / "roles/llm_router/templates/mcp-servers.yaml.j2").read_text(
        encoding="utf-8"
    )
    return yaml.safe_load(render(template, context))["mcp_servers"]


def test_switches_default_off_and_only_two_slack_tiers_exist() -> None:
    assert ROUTER["llm_router_hermes_slack_clerk_key_enabled"] is False
    assert ROUTER["llm_router_hermes_slack_clerk_variants_enabled"] is False
    by_id = {row["id"]: row for row in _tiers()}
    assert set(by_id) == {"slack-clerk-read", "slack-clerk-post"}

    read = by_id["slack-clerk-read"]
    assert read == {
        "id": "slack-clerk-read",
        "app": "slack-native",
        "tier": "read",
        "token_field": "SLACK_CLERK_BOT_TOKEN",
        "allowed_tools": READ_TOOLS,
    }
    post = by_id["slack-clerk-post"]
    assert post == {
        "id": "slack-clerk-post",
        "app": "slack-native",
        "tier": "write",
        "token_field": "SLACK_CLERK_BOT_TOKEN",
        "allowed_tools": POST_TOOLS,
    }
    assert "write" in ROUTER["llm_router_app_agent_trusted_tiers"]
    assert "conversations_add_message" not in read["allowed_tools"]
    assert "conversations_add_message" in post["allowed_tools"]


def test_app_runs_the_pinned_slack_container_over_stdio() -> None:
    app = ROUTER["llm_router_app_agent_apps"]["slack-native"]
    assert app["transport"] == "stdio"
    assert app["command"] == "/usr/bin/docker"
    assert "ghcr.io/korotovsky/slack-mcp-server:v1.3.0" in app["args"]
    assert app["token_env"] == "SLACK_MCP_XOXB_TOKEN"
    assert app["url_env"] == "SLACK_MCP_ADD_MESSAGE_TOOL"
    assert app["url"] == "{{ llm_router_slack_clerk_post_channels }}"
    channels = ROUTER["llm_router_slack_clerk_post_channels"]
    assert render(channels, {**ROUTER, "bao_local_llm_secrets": {}}, lenient=True) == ""
    assert yaml.safe_load(
        render(
            channels,
            {**ROUTER, "bao_local_llm_secrets": {"SLACK_MCP_ADD_MESSAGE_TOOL": "channel-placeholder-list"}},
            lenient=True,
        )
    ) == "channel-placeholder-list"


def test_gates_off_render_no_slack_server_and_variants_register_their_single_server() -> None:
    _, disabled_context = _matrix(False, False)
    disabled_servers = _servers(disabled_context)
    assert not any(server.startswith("slack_clerk_") for server in disabled_servers)

    matrix, context = _matrix(True, True)
    servers = _servers(context)
    slack_servers = {name: server for name, server in servers.items() if name.startswith("slack_clerk_")}
    assert set(slack_servers) == {"slack_clerk_read", "slack_clerk_post"}
    assert slack_servers["slack_clerk_read"]["transport"] == "stdio"
    assert slack_servers["slack_clerk_read"]["allowed_tools"] == READ_TOOLS
    assert slack_servers["slack_clerk_post"]["allowed_tools"] == POST_TOOLS
    assert slack_servers["slack_clerk_read"]["env"]["SLACK_MCP_XOXB_TOKEN"].startswith("os.environ/")
    assert slack_servers["slack_clerk_post"]["env"]["SLACK_MCP_ADD_MESSAGE_TOOL"].startswith("os.environ/")

    registered = {row["server_id"] for row in matrix if row["enabled"]}
    for profile in context["hermes_agent_profiles"]:
        if profile["name"] in PROFILE_MCP:
            assert len(profile["mcp"]) == 1
            assert profile["mcp"][0] == PROFILE_MCP[profile["name"]]
            assert profile["mcp"][0] in registered

    assert {row["id"] for row in matrix if row["app"] == "slack-native" and row["enabled"]} == {
        "slack-clerk-read", "slack-clerk-post",
    }
