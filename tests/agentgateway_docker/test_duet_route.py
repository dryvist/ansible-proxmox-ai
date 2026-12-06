"""Claude Duet's /duet route: every MCP server in the catalog by default, `duet: false`
on a catalog row the only way off, Duet's own app logins from the shared
agent_app_logins rows, a Cloudflare Access JWT in, the gateway's own credentials
out, and no delete tool."""

from __future__ import annotations

from typing import Any

import pytest
import yaml
from catalog_render import APP_LOGINS, REPO_ROOT
from cel_subset import authorize
from test_authz_render import ENV, ROLE_DEFAULTS, TASKS, _render, _route_for_path, _routes
from test_sidecar_dependencies import _services

TEAM = "example.cloudflareaccess.com"
AUD = "example-access-aud-tag"
VIKUNJA_TOKEN = "tk_example-duet-vikunja"
VIKUNJA_DUET_URL = "https://vikunja.example.com/api/v2/mcp"
ZAMMAD_TOKEN = "example-duet-zammad"
ZAMMAD_URL = "https://zammad.example.com/api/v1"
AGENTMAIL_KEY = "am_example-duet-agentmail"
CRAWL4AI_TOKEN = "example-crawl4ai-token"
CREDENTIAL_HEADERS = ROLE_DEFAULTS["agentgateway_docker_caller_credential_headers"]
OPT_OUTS = {"splunk", "vikunja-clerk"}
ACCESS = {
    "agentgateway_docker_duet_active": True,
    "agentgateway_docker_duet_access_team_domain": TEAM,
    "agentgateway_docker_duet_access_audience": AUD,
}
# Duet's Vikunja and Zammad logins seeded on their agent-tier leaves, as the
# reader domains publish them; YouTrack's not yet, nor the AgentMail key.
DUET_LEAVES = {
    "app-agent-vikunja-duet": {"VIKUNJA_AGENT_DUET_TOKEN": VIKUNJA_TOKEN},
    "app-agent-zammad-duet": {"ZAMMAD_AGENT_DUET_TOKEN": ZAMMAD_TOKEN},
}
ON = {
    **ACCESS,
    "openbao_secrets_by_domain": DUET_LEAVES,
    "agentgateway_docker_zammad_url": ZAMMAD_URL,
}
WITH_AGENTMAIL = {**ON, "agentgateway_docker_agentmail_key": AGENTMAIL_KEY}
CRAWL4AI = {
    "agentgateway_docker_crawl4ai_mcp_enabled": True,
    "agentgateway_docker_crawl4ai_mcp_url": "https://crawl4ai.example.com/mcp/sse",
    "agentgateway_docker_crawl4ai_api_token": CRAWL4AI_TOKEN,
}
CLERK = {
    "agentgateway_docker_vikunja_clerk_enabled": True,
    "agentgateway_docker_vikunja_clerk_api_token": "example-clerk-api-token",
    "agentgateway_docker_vikunja_clerk_http_token": "c" * 32,
}
LINEAR = {
    "name": "linear",
    "host": "https://mcp.linear.app/mcp",
    "allowed_tools": ["list_issues", "get_issue"],
    "backend_token": "example-linear-token",
    "inbound_token": "i" * 32,
}
PROXIED = {"agentgateway_docker_proxied_mcp_targets": [LINEAR]}
DIFY = {"agentgateway_docker_dify_mcp_targets": [{"name": "research_agent", "url": "https://dify.example.com/mcp/x"}]}
EVERYTHING = {**WITH_AGENTMAIL, **CRAWL4AI, **CLERK, **PROXIED, **DIFY}


def _default(name: str, **context: Any) -> str:
    """Render one role default the way a play would, with these inputs."""
    return ENV.from_string(ROLE_DEFAULTS[name]).render(**context).strip()


def _duet_route(extra: dict[str, Any] | None = None) -> dict[str, Any]:
    return _route_for_path(_routes(_render(extra=extra or ON)), "/duet")


def _targets(route: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {target["name"]: target for target in route["backends"][0]["mcp"]["targets"]}


def _per_path_target(extra: dict[str, Any], path: str) -> dict[str, Any]:
    route = _route_for_path(_routes(_render(extra=extra)), path)
    return route["backends"][0]["mcp"]["targets"][0]


def _allowed(extra: dict[str, Any], target: str, tool: str) -> bool:
    rules = _duet_route(extra)["policies"]["mcpAuthorization"]["rules"]
    return authorize(rules, {"mcp": {"tool": {"target": target, "name": tool}}})[0]


def _app_tokens(logins: list[dict[str, Any]], leaves: dict[str, Any]) -> dict[str, str]:
    rendered = _default(
        "agentgateway_docker_duet_app_tokens", agent_app_logins=logins, openbao_secrets_by_domain=leaves
    )
    return yaml.safe_load(rendered)


def test_route_is_absent_while_inactive() -> None:
    assert "/duet" not in _render()


def test_route_goes_active_with_access_inputs_and_any_server() -> None:
    def active(**overrides: Any) -> bool:
        context = {
            "agentgateway_docker_duet_enabled": True,
            "agentgateway_docker_duet_access_team_domain": TEAM,
            "agentgateway_docker_duet_access_audience": AUD,
            "agentgateway_docker_duet_entries": [{"name": "context7"}],
            **overrides,
        }
        return _default("agentgateway_docker_duet_active", **context) == "True"

    assert active()
    assert not active(agentgateway_docker_duet_enabled=False)
    assert not active(agentgateway_docker_duet_access_team_domain=" ")
    assert not active(agentgateway_docker_duet_access_audience="")
    assert not active(agentgateway_docker_duet_entries=[])


def test_splunk_and_the_vikunja_clerk_opt_out_on_their_own_rows() -> None:
    splunk = next(t for t in ROLE_DEFAULTS["agentgateway_docker_mcp_targets"] if t["name"] == "splunk")

    assert splunk["duet"] is False
    assert "'name': 'vikunja-clerk', 'duet': false" in ROLE_DEFAULTS["agentgateway_docker_mcp_catalog"]


def test_every_catalog_server_reaches_duet_except_the_opt_outs() -> None:
    routes = _routes(_render(extra=EVERYTHING))
    duet = _targets(_route_for_path(routes, "/duet"))
    per_path = {
        route["backends"][0]["mcp"]["targets"][0]["name"]
        for route in routes
        if "mcp" in route["backends"][0] and route["matches"][0]["path"].get("exact") != "/duet"
    }

    assert per_path >= OPT_OUTS
    # Every server with a per-path route, plus Zammad (Duet's own login in a
    # sidecar) and AgentMail, minus the rows with duet: false; underscores in a
    # name become hyphens.
    expected = {name.replace("_", "-") for name in per_path | {"zammad", "agentmail"}} - OPT_OUTS
    assert set(duet) == expected
    assert {"context7", "memory", "docs", "vikunja", "nautobot", "crawl4ai", "linear", "research-agent"} <= set(duet)


def test_duet_uses_the_same_target_block_as_each_per_path_route() -> None:
    duet = _targets(_duet_route(EVERYTHING))

    for name in ("context7", "memory", "docs", "nautobot", "crawl4ai", "linear"):
        assert duet[name] == _per_path_target(EVERYTHING, f"/{name}")
    dify = _per_path_target(EVERYTHING, "/agents/research_agent")
    assert duet["research-agent"] == {**dify, "name": "research-agent"}


def test_duet_false_on_a_row_is_the_only_way_off() -> None:
    assert "context7" in _targets(_duet_route())
    targets = [
        {"name": "splunk", "host": "https://splunk.example.com/services/mcp", "tls_insecure": True, "duet": False},
        {"name": "context7", "host": "https://context7.example.com/mcp", "tls_insecure": False, "duet": False},
    ]
    proxied = {"agentgateway_docker_proxied_mcp_targets": [{**LINEAR, "duet": False}]}

    assert "context7" not in _targets(_duet_route({**ON, "agentgateway_docker_mcp_targets": targets}))
    assert "linear" not in _targets(_duet_route({**ON, **proxied}))


def test_one_dead_server_does_not_take_the_route_down_and_names_are_stable() -> None:
    mcp = _duet_route(EVERYTHING)["backends"][0]["mcp"]

    assert mcp["failureMode"] == "failOpen"
    assert mcp["prefixMode"] == "always"
    assert all("_" not in target["name"] for target in mcp["targets"])


def test_duet_logins_come_from_the_shared_app_login_rows_trimmed() -> None:
    leaves = {
        "app-agent-vikunja-duet": {"VIKUNJA_AGENT_DUET_TOKEN": VIKUNJA_TOKEN + "\n"},
        "app-agent-zammad-duet": {"ZAMMAD_AGENT_DUET_TOKEN": ZAMMAD_TOKEN},
        # Another agent's login on the same app is never Duet's.
        "app-agent-vikunja-write": {"VIKUNJA_AGENT_WRITE_TOKEN": "example-write-token"},
        "app-agent-youtrack-duet": {"YOUTRACK_AGENT_DUET_TOKEN": " "},
    }

    assert {row["app"] for row in APP_LOGINS if row["agent"] == "duet"} == {"vikunja", "zammad", "youtrack"}
    # An unseeded login (YouTrack's blank leaf) is left out.
    assert _app_tokens(APP_LOGINS, leaves) == {"vikunja": VIKUNJA_TOKEN, "zammad": ZAMMAD_TOKEN}
    assert _app_tokens(APP_LOGINS, {}) == {}
    assert _app_tokens([], leaves) == {}


def test_a_new_app_login_reaches_duet_with_no_edit() -> None:
    row = {"app": "example", "agent": "duet", "tier": "example-duet", "token_field": "EXAMPLE_AGENT_DUET_TOKEN"}
    leaves = {"app-agent-example-duet": {"EXAMPLE_AGENT_DUET_TOKEN": "example-token"}}

    assert _app_tokens([*APP_LOGINS, row], leaves) == {"example": "example-token"}


def test_vikunja_login_target_is_the_native_mcp_endpoint_on_the_same_vhost() -> None:
    assert _default(
        "agentgateway_docker_vikunja_native_mcp_url",
        agentgateway_docker_vikunja_url="https://vikunja.example.com/api/v1\n",
    ) == VIKUNJA_DUET_URL


def test_route_requires_the_cloudflare_access_jwt() -> None:
    jwt = _duet_route()["policies"]["jwtAuth"]

    assert jwt == {
        "mode": "strict",
        "location": {"header": {"name": "cf-access-jwt-assertion"}},
        "issuer": f"https://{TEAM}",
        "audiences": [AUD],
        "jwks": {"url": f"https://{TEAM}/cdn-cgi/access/certs"},
    }


def test_route_strips_caller_credentials_and_uses_duets_own_logins() -> None:
    route = _duet_route()
    targets = _targets(route)

    assert set(route["policies"]) == {"jwtAuth", "mcpAuthorization", "requestHeaderModifier"}
    assert route["policies"]["requestHeaderModifier"] == {"remove": CREDENTIAL_HEADERS}
    assert targets["vikunja"] == {
        "name": "vikunja",
        "mcp": {"host": VIKUNJA_DUET_URL},
        "policies": {
            "backendAuth": {
                "key": {
                    "value": VIKUNJA_TOKEN,
                    "location": {"header": {"name": "authorization", "prefix": "Bearer "}},
                }
            }
        },
    }
    assert targets["zammad"] == {"name": "zammad", "mcp": {"host": "http://mcp-zammad-duet:8005/mcp/"}}
    # Duet's own login never reaches the per-path route.
    assert _per_path_target(ON, "/vikunja") == _per_path_target(ACCESS, "/vikunja")


def test_vikunja_falls_back_to_the_read_only_sidecar_until_duets_login_is_seeded() -> None:
    targets = _targets(_duet_route(ACCESS))

    assert targets["vikunja"] == _per_path_target(ACCESS, "/vikunja")
    assert "zammad" not in targets


def test_agentmail_key_comes_from_the_apps_domain_trimmed() -> None:
    apps = {"openbao_secrets_by_domain": {"apps": {"AGENTMAIL_ADMIN_API_KEY": AGENTMAIL_KEY + "\n"}}}

    assert _default("agentgateway_docker_agentmail_key", **apps) == AGENTMAIL_KEY
    assert _default("agentgateway_docker_agentmail_key", openbao_secrets_by_domain={}) == ""


def test_agentmail_key_is_fetched_with_no_switch() -> None:
    domains = yaml.safe_load(
        (REPO_ROOT / "inventory/group_vars/all/openbao_secrets/10-domains.yml").read_text()
    )["_openbao_secrets_static_domains_fleet"]
    apps = next(domain for domain in domains if domain["name"] == "apps")

    assert {"mount": "admin", "path": "ext-ai/agentmail/main/management", "optional": True} in apps["paths"]


def test_agentmail_server_is_absent_until_its_key_is_seeded() -> None:
    assert "agentmail" not in _targets(_duet_route())
    assert "am_" not in _render(extra=ON)


def test_agentmail_server_sends_the_gateway_held_key_as_x_api_key() -> None:
    targets = _targets(_duet_route(WITH_AGENTMAIL))

    assert targets["agentmail"] == {
        "name": "agentmail",
        "mcp": {"host": "https://mcp.agentmail.to/mcp"},
        "policies": {
            "backendAuth": {"key": {"value": AGENTMAIL_KEY, "location": {"header": {"name": "x-api-key"}}}}
        },
    }


@pytest.mark.parametrize(
    ("target", "tool", "allowed"),
    [
        ("agentmail", "list_inboxes", True),
        ("agentmail", "send_message", True),
        ("agentmail", "delete_inbox", False),
        ("agentmail", "connect_app", False),
        ("agentmail", "authorize_inbox", False),
        ("agentmail", "agent_attach_human", False),
        ("agentmail", "agent_verify", False),
        ("agentmail", "join_labs", False),
        ("agentmail", "list_apps", True),
        # AgentMail's denied names bind AgentMail only.
        ("vikunja", "connect_app", True),
        ("vikunja", "tasks_list", True),
        ("vikunja", "Delete_Task", False),
        ("vikunja", "tasks_DELETE", False),
        ("zammad", "zammad_update_ticket", True),
        ("zammad", "zammad_delete_attachment", False),
        ("memory", "qdrant-store", True),
        # A server with an allow-list admits only its listed tools.
        ("crawl4ai", "md", True),
        ("crawl4ai", "crawl", False),
        ("linear", "list_issues", True),
        ("linear", "create_issue", False),
        ("research-agent", "run", True),
    ],
)
def test_tool_rule(target: str, tool: str, allowed: bool) -> None:
    assert _allowed(EVERYTHING, target, tool) is allowed


def test_zammad_sidecar_runs_only_while_zammad_is_on_duet() -> None:
    on = {
        "agentgateway_docker_duet_active": True,
        "agentgateway_docker_duet_entries": [{"name": "zammad"}],
        "agentgateway_docker_zammad_url": ZAMMAD_URL,
        "agentgateway_docker_zammad_mcp_token": ZAMMAD_TOKEN,
    }
    sidecar = _services(on)["mcp-zammad-duet"]

    assert sidecar["image"] == ROLE_DEFAULTS["agentgateway_docker_zammad_mcp_image"]
    assert "@sha256:" in sidecar["image"]
    assert sidecar["environment"] == {
        "MCP_TRANSPORT": "http",
        "MCP_HOST": "0.0.0.0",
        "MCP_PORT": "8005",
        "ZAMMAD_URL": ZAMMAD_URL,
        "ZAMMAD_HTTP_TOKEN": ZAMMAD_TOKEN,
    }
    assert not sidecar.get("ports")
    assert "mcp-zammad-duet" not in _services({**on, "agentgateway_docker_duet_active": False})
    assert "mcp-zammad-duet" not in _services({**on, "agentgateway_docker_duet_entries": [{"name": "docs"}]})


def test_zammad_sidecar_holds_duets_own_zammad_login() -> None:
    tokens = {"vikunja": VIKUNJA_TOKEN, "zammad": ZAMMAD_TOKEN}

    assert _default("agentgateway_docker_zammad_mcp_token", agentgateway_docker_duet_app_tokens=tokens) == ZAMMAD_TOKEN
    assert _default("agentgateway_docker_zammad_mcp_token", agentgateway_docker_duet_app_tokens={}) == ""


def test_config_holding_any_inline_credential_is_group_readable_only() -> None:
    tasks = yaml.safe_load(TASKS.read_text())
    config_task = next(task for task in tasks if task.get("name") == "Deploy agentgateway config")
    gate = config_task["vars"]["agentgateway_docker_config_holds_secrets"]
    inline = {"target": {"policies": {"backendAuth": {"key": {"value": "inline"}}}}}
    from_file = {"target": {"policies": {"backendAuth": {"key": {"value": {"file": "/f"}}}}}}

    assert config_task["no_log"] is True
    for catalog, duet_entries, roster_keys, holds in (
        ([inline], [], {}, "True"),
        ([from_file], [], {}, "False"),
        # Duet's own login is set on its /duet target, not on the catalog row.
        ([from_file], [inline], {}, "True"),
        ([], [], {"agent": "key"}, "True"),
        ([], [], {}, "False"),
    ):
        rendered = ENV.from_string(gate).render(
            agentgateway_docker_mcp_catalog=catalog,
            agentgateway_docker_duet_entries=duet_entries,
            agentgateway_docker_roster_keys=roster_keys,
        )
        assert rendered.strip() == holds
    template = config_task["ansible.builtin.template"]
    # The gate var is a folded string, so a bare truthiness test would treat "False" as true.
    for holds, group, mode in (("True", "65532", "0640"), ("False", "root", "0644")):
        context = {"agentgateway_docker_config_holds_secrets": holds, "agentgateway_docker_container_gid": 65532}
        assert ENV.from_string(template["group"]).render(**context) == group
        assert ENV.from_string(template["mode"]).render(**context) == mode
