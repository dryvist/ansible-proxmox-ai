"""Claude Duet's /duet route: Cloudflare Access JWT in, Duet's own credentials out,
Vikunja, Zammad and (once its key is seeded) AgentMail multiplexed on one route,
and no delete or denied tool."""

from __future__ import annotations

from typing import Any

import pytest
import yaml
from cel_subset import authorize
from test_authz_render import ENV, ROLE_DEFAULTS, TASKS, _render, _route_for_path, _routes
from test_sidecar_dependencies import _services

TEAM = "example.cloudflareaccess.com"
AUD = "example-access-aud-tag"
VIKUNJA_TOKEN = "tk_example-duet-vikunja"
ZAMMAD_TOKEN = "example-duet-zammad"
ZAMMAD_URL = "https://zammad.example.com/api/v1"
AGENTMAIL_KEY = "am_example-duet-agentmail"
CREDENTIAL_HEADERS = ROLE_DEFAULTS["agentgateway_docker_caller_credential_headers"]
DENIED_TOOL_PATTERN = ENV.from_string(ROLE_DEFAULTS["agentgateway_docker_duet_denied_tool_pattern"]).render(
    agentgateway_docker_duet_denied_tools=ROLE_DEFAULTS["agentgateway_docker_duet_denied_tools"]
)
ON = {
    "agentgateway_docker_duet_active": True,
    "agentgateway_docker_duet_access_team_domain": TEAM,
    "agentgateway_docker_duet_access_audience": AUD,
    "agentgateway_docker_duet_vikunja_token": VIKUNJA_TOKEN,
    "agentgateway_docker_duet_vikunja_mcp_url": "https://vikunja.example.com/api/v2/mcp",
    "agentgateway_docker_duet_zammad_mcp_port": ROLE_DEFAULTS["agentgateway_docker_duet_zammad_mcp_port"],
    "agentgateway_docker_duet_denied_tool_pattern": DENIED_TOOL_PATTERN,
    "agentgateway_docker_duet_agentmail_mcp_url": ROLE_DEFAULTS["agentgateway_docker_duet_agentmail_mcp_url"],
    "agentgateway_docker_duet_agentmail_key": "",
}
WITH_AGENTMAIL = {**ON, "agentgateway_docker_duet_agentmail_key": AGENTMAIL_KEY}
SECRETS = {
    "openbao_secrets_by_domain": {
        "app-agent-vikunja-duet": {"VIKUNJA_AGENT_DUET_TOKEN": VIKUNJA_TOKEN + "\n"},
        "app-agent-zammad-duet": {"ZAMMAD_DUET_TOKEN": ZAMMAD_TOKEN},
    },
    "bao_local_llm_secrets": {"ZAMMAD_MCP_URL": ZAMMAD_URL},
    "agentgateway_docker_duet_enabled": True,
    "agentgateway_docker_duet_access_team_domain": TEAM,
    "agentgateway_docker_duet_access_audience": AUD,
}


def _default(name: str, **context: Any) -> str:
    """Render one role default the way a play would, with these inputs."""
    rendered = ENV.from_string(ROLE_DEFAULTS[name]).render(**context)
    return rendered.strip()


def _active(**context: Any) -> bool:
    values = {**SECRETS, **context}
    for name in (
        "agentgateway_docker_duet_vikunja_token",
        "agentgateway_docker_duet_zammad_token",
        "agentgateway_docker_duet_zammad_url",
    ):
        values[name] = _default(name, **values)
    return _default("agentgateway_docker_duet_active", **values) == "True"


def _duet_route(extra: dict[str, Any] | None = None) -> dict[str, Any]:
    return _route_for_path(_routes(_render(extra=extra or ON)), "/duet")


def _targets(route: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {target["name"]: target for target in route["backends"][0]["mcp"]["targets"]}


def test_route_is_absent_while_inactive() -> None:
    assert "/duet" not in _render()


def test_every_input_is_required_before_the_route_goes_active() -> None:
    assert _active()
    assert not _active(agentgateway_docker_duet_enabled=False)
    assert not _active(agentgateway_docker_duet_access_team_domain="")
    assert not _active(agentgateway_docker_duet_access_audience="")
    assert not _active(bao_local_llm_secrets={})
    tiers = SECRETS["openbao_secrets_by_domain"]
    for missing in tiers:
        assert not _active(openbao_secrets_by_domain={k: v for k, v in tiers.items() if k != missing})


def test_tokens_come_from_the_duet_tier_leaves_trimmed() -> None:
    assert _default("agentgateway_docker_duet_vikunja_token", **SECRETS) == VIKUNJA_TOKEN
    assert _default("agentgateway_docker_duet_zammad_token", **SECRETS) == ZAMMAD_TOKEN


def test_vikunja_target_is_the_native_mcp_endpoint_on_the_same_vhost() -> None:
    assert _default(
        "agentgateway_docker_duet_vikunja_mcp_url",
        agentgateway_docker_vikunja_url="https://vikunja.example.com/api/v1\n",
    ) == "https://vikunja.example.com/api/v2/mcp"


def test_route_requires_the_cloudflare_access_jwt() -> None:
    jwt = _duet_route()["policies"]["jwtAuth"]

    assert jwt == {
        "mode": "strict",
        "location": {"header": {"name": "cf-access-jwt-assertion"}},
        "issuer": f"https://{TEAM}",
        "audiences": [AUD],
        "jwks": {"url": f"https://{TEAM}/cdn-cgi/access/certs"},
    }


def test_route_strips_caller_credentials_and_each_backend_holds_its_own() -> None:
    route = _duet_route()
    targets = {target["name"]: target for target in route["backends"][0]["mcp"]["targets"]}

    assert set(route["policies"]) == {"jwtAuth", "mcpAuthorization", "requestHeaderModifier"}
    assert route["policies"]["requestHeaderModifier"] == {"remove": CREDENTIAL_HEADERS}
    assert set(targets) == {"vikunja", "zammad"}
    assert targets["vikunja"]["mcp"]["host"] == ON["agentgateway_docker_duet_vikunja_mcp_url"]
    assert targets["vikunja"]["policies"]["backendAuth"]["key"] == {
        "value": VIKUNJA_TOKEN,
        "location": {"header": {"name": "authorization", "prefix": "Bearer "}},
    }
    assert targets["zammad"] == {"name": "zammad", "mcp": {"host": "http://mcp-zammad-duet:8005/mcp/"}}


def test_agentmail_key_comes_from_the_apps_domain_trimmed() -> None:
    apps = {"openbao_secrets_by_domain": {"apps": {"AGENTMAIL_ADMIN_API_KEY": AGENTMAIL_KEY + "\n"}}}

    assert _default("agentgateway_docker_duet_agentmail_key", **apps) == AGENTMAIL_KEY
    assert _default("agentgateway_docker_duet_agentmail_key", openbao_secrets_by_domain={}) == ""


def test_agentmail_backend_is_absent_until_its_key_is_seeded() -> None:
    assert "agentmail" not in _targets(_duet_route())
    assert "am_" not in _render(extra=ON)


def test_agentmail_backend_sends_the_gateway_held_key_as_x_api_key() -> None:
    route = _duet_route(WITH_AGENTMAIL)
    targets = _targets(route)

    assert set(targets) == {"vikunja", "zammad", "agentmail"}
    assert targets["agentmail"] == {
        "name": "agentmail",
        "mcp": {"host": "https://mcp.agentmail.to/mcp"},
        "policies": {
            "backendAuth": {"key": {"value": AGENTMAIL_KEY, "location": {"header": {"name": "x-api-key"}}}}
        },
    }
    # The caller's own credentials are still stripped before every backend.
    assert route["policies"]["requestHeaderModifier"] == {"remove": CREDENTIAL_HEADERS}


@pytest.mark.parametrize(
    ("target", "tool", "allowed"),
    [
        ("agentmail", "list_inboxes", True),
        ("agentmail", "create_inbox", True),
        ("agentmail", "send_message", True),
        ("agentmail", "delete_inbox", False),
        ("agentmail", "connect_app", False),
        ("agentmail", "agentmail_connect_app", False),
        ("agentmail", "authorize_inbox", False),
        ("agentmail", "agent_attach_human", False),
        ("agentmail", "agent_verify", False),
        ("agentmail", "Join_Labs", False),
        ("agentmail", "list_apps", True),
        ("vikunja", "tasks_list", True),
        ("vikunja", "do_action", True),
        ("zammad", "zammad_update_ticket", True),
        ("zammad", "zammad_add_ticket_tag", True),
        ("zammad", "zammad_delete_attachment", False),
        ("vikunja", "Delete_Task", False),
        ("vikunja", "tasks_DELETE", False),
    ],
)
def test_no_delete_tool_is_callable(target: str, tool: str, allowed: bool) -> None:
    rules = _duet_route(WITH_AGENTMAIL)["policies"]["mcpAuthorization"]["rules"]
    assert authorize(rules, {"mcp": {"tool": {"target": target, "name": tool}}})[0] is allowed


def test_zammad_sidecar_runs_streamable_http_on_the_compose_network_only() -> None:
    services = _services(
        {
            "agentgateway_docker_duet_active": True,
            "agentgateway_docker_duet_zammad_url": ZAMMAD_URL,
            "agentgateway_docker_duet_zammad_token": ZAMMAD_TOKEN,
        }
    )
    sidecar = services["mcp-zammad-duet"]

    assert sidecar["image"] == ROLE_DEFAULTS["agentgateway_docker_duet_zammad_mcp_image"]
    assert "@sha256:" in sidecar["image"]
    assert sidecar["environment"] == {
        "MCP_TRANSPORT": "http",
        "MCP_HOST": "0.0.0.0",
        "MCP_PORT": "8005",
        "ZAMMAD_URL": ZAMMAD_URL,
        "ZAMMAD_HTTP_TOKEN": ZAMMAD_TOKEN,
    }
    assert not sidecar.get("ports")
    assert "mcp-zammad-duet" not in _services()


def test_config_holding_the_duet_token_is_group_readable_only() -> None:
    tasks = yaml.safe_load(TASKS.read_text())
    config_task = next(task for task in tasks if task.get("name") == "Deploy agentgateway config")

    assert config_task["no_log"] is True
    assert "agentgateway_docker_duet_active" in config_task["vars"]["agentgateway_docker_config_holds_secrets"]
    template = config_task["ansible.builtin.template"]
    # The gate var is a folded string, so a bare truthiness test would treat "False" as true.
    for holds, group, mode in (("True", "65532", "0640"), ("False", "root", "0644")):
        context = {"agentgateway_docker_config_holds_secrets": holds, "agentgateway_docker_container_gid": 65532}
        assert ENV.from_string(template["group"]).render(**context) == group
        assert ENV.from_string(template["mode"]).render(**context) == mode
