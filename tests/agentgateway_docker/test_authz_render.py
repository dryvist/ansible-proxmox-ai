"""Per-agent keys protect owned agentgateway routes and staged MCP auth."""

from __future__ import annotations

import ast
import hashlib
import re
from pathlib import Path
from typing import Any

import jinja2
import pytest
import yaml
from ansible.plugins.filter.core import FilterModule
from ansible.plugins.test.core import TestModule as AnsibleTestModule

from _group_vars import load_group_vars_all

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULTS_DIR = REPO_ROOT / "roles/agentgateway_docker/defaults/main"
TASKS = REPO_ROOT / "roles/agentgateway_docker/tasks/main.yml"
TEMPLATE = REPO_ROOT / "roles/agentgateway_docker/templates/config.yaml.j2"
# The shared-route auth policies are normalized below so this remains a check of
# the rest of the config render. Facade defaults and route identity are covered
# in test_facade_route.py.
BASELINE_SHA256 = "dddd7b3f35a33f43b89eff94dd5c777ecfe7e8b0eb94fdaf6a0a0e11b8d92dbd"
MCP_ROUTE_PATHS = ("/memory", "/docs", "/vikunja", "/nautobot")

AGENTS = {
    "splunk-heimdall": {"owns": ["splunk"]},
    "other-agent": {"owns": []},
}
KEYS = {
    "splunk_heimdall_agentgateway_key": "example-key-splunk-owner",
    "other_agent_agentgateway_key": "example-key-other-agent",
}

ENV = jinja2.Environment(
    loader=jinja2.FileSystemLoader(TEMPLATE.parent),
    undefined=jinja2.StrictUndefined,
    trim_blocks=True,
)
ENV.filters.update(FilterModule().filters())
ENV.tests.update(AnsibleTestModule().tests())
# Mirror Ansible's undef(hint) global: rendering the result raises with the hint.
ENV.globals["undef"] = lambda hint="": jinja2.StrictUndefined(hint=hint)
INVENTORY_VARS = load_group_vars_all()
FACADE_DEFAULTS = yaml.safe_load((DEFAULTS_DIR / "40-facade.yml").read_text())
ROLE_DEFAULTS: dict[str, Any] = {}
for defaults_file in sorted(path for path in DEFAULTS_DIR.iterdir() if path.is_file()):
    ROLE_DEFAULTS.update(yaml.safe_load(defaults_file.read_text()))
HINDSIGHT_DEFAULTS = yaml.safe_load(
    (REPO_ROOT / "roles/agentgateway_docker/defaults/main/20-hindsight-acl.yml").read_text()
)
TEMPLATE_SOURCE = TEMPLATE.read_text()


# Inputs the MCP catalog and the Duet route read, at their unseeded values; a
# test seeds any of them through `extra`.
CATALOG_INPUTS = {
    "agentgateway_docker_duet_vikunja_token": "",
    "agentgateway_docker_duet_zammad_token": "",
    "agentgateway_docker_duet_zammad_url": "",
    "agentgateway_docker_duet_agentmail_key": "",
    **{
        name: ROLE_DEFAULTS[name]
        for name in (
            "agentgateway_docker_proxied_mcp_secrets_path",
            "agentgateway_docker_nautobot_openapi_schema_path",
            "agentgateway_docker_nautobot_openapi_token_path",
            "agentgateway_docker_duet_zammad_mcp_port",
            "agentgateway_docker_duet_agentmail_mcp_url",
            "agentgateway_docker_agentmail_denied_tools",
            "agentgateway_docker_duet_opt_out",
        )
    },
}
# Role defaults a play derives from the inputs, in dependency order.
CATALOG_DERIVED = (
    "agentgateway_docker_mcp_catalog",
    "agentgateway_docker_mcp_catalog_by_name",
    "agentgateway_docker_duet_entries",
)


def derive_default(name: str, context: dict[str, Any]) -> Any:
    """Render one role default to a value, as Ansible's templating does."""
    rendered = ENV.from_string(ROLE_DEFAULTS[name]).render(**context).strip()
    try:
        return ast.literal_eval(rendered)
    except (ValueError, SyntaxError):
        return rendered


def derive_catalog(context: dict[str, Any]) -> dict[str, Any]:
    """Fill the catalog and the Duet values a play derives, unless a test set them."""
    for name, value in CATALOG_INPUTS.items():
        context.setdefault(name, value)
    for name in CATALOG_DERIVED:
        if name not in context:
            context[name] = derive_default(name, context)
    if "agentgateway_docker_duet_tool_rule" not in context:
        context["agentgateway_docker_duet_tool_rule"] = derive_default("agentgateway_docker_duet_tool_rule", context)
    return context


def _render_map(expression: str, **context: Any) -> dict[str, Any]:
    return yaml.safe_load(ENV.from_string(expression).render(**context))


def _render_callers(roster: dict[str, Any], registry: dict[str, Any] | None = None) -> dict[str, Any]:
    """`ai_callers` as inventory/group_vars/all derives it: registry plus roster."""
    # The test environment's strict undefined cannot evaluate `| default`, so an unloaded
    # registry is passed as empty, which is what the default yields in a play.
    return _render_map(INVENTORY_VARS["ai_callers"], ai_agents=roster, agent_callers_registry=registry or {})


def _render_key_fields(roster: dict[str, Any], registry: dict[str, Any] | None = None) -> dict[str, Any]:
    return _render_map(
        INVENTORY_VARS["ai_agent_gateway_key_fields"],
        ai_callers=_render_callers(roster, registry),
        agent_callers_registry=registry or {},
    )


def _render(
    agents: dict[str, Any] | None = None,
    owners: dict[str, str] | None = None,
    keys: dict[str, str] | None = None,
    extra: dict[str, Any] | None = None,
    template_source: str | None = None,
    registry: dict[str, Any] | None = None,
) -> str:
    roster = agents or {}
    key_fields = _render_key_fields(roster, registry)
    roster_keys = _render_map(
        ROLE_DEFAULTS["agentgateway_docker_roster_keys"],
        ai_agent_gateway_key_fields=key_fields,
        openbao_secrets_by_domain={"agentgateway-agent-keys": keys or {}},
    )
    callers = _render_callers(roster, registry)
    roster_tiers = _render_map(
        HINDSIGHT_DEFAULTS["agentgateway_docker_hindsight_roster_tiers"],
        agentgateway_docker_roster_keys=roster_keys,
        ai_callers=callers,
    )
    context = {
        "ansible_managed": "managed by test",
        "agentgateway_docker_admin_port": 15001,
        "agentgateway_docker_metrics_port": 15002,
        "agentgateway_docker_otlp_endpoint": "http://otel.example.com:4318",
        "agentgateway_docker_trace_sampling": "true",
        "agentgateway_docker_proxy_port": 15000,
        "agentgateway_docker_mcp_route_auth_mode": ROLE_DEFAULTS["agentgateway_docker_mcp_route_auth_mode"],
        "agentgateway_docker_mcp_targets": [
            {
                "name": "splunk",
                "host": "https://splunk.example.com/services/mcp",
                "tls_insecure": True,
            },
            {
                "name": "context7",
                "host": "https://context7.example.com/mcp",
                "tls_insecure": False,
            },
        ],
        "agentgateway_docker_qdrant_mcp_enabled": True,
        "agentgateway_docker_qdrant_memory_mcp_api_key": "example-memory-key",
        "agentgateway_docker_qdrant_mcp_port": 8000,
        "agentgateway_docker_docs_mcp_enabled": True,
        "agentgateway_docker_qdrant_api_key": "example-docs-key",
        "agentgateway_docker_docs_mcp_port": 8001,
        "agentgateway_docker_vikunja_mcp_enabled": True,
        "agentgateway_docker_vikunja_read_token": "example-vikunja-token",
        "agentgateway_docker_vikunja_mcp_port": 8002,
        # Crawl4AI route defaults: disabled, so the pinned baseline render is
        # byte-for-byte unchanged; the enabled render is tested in
        # test_crawl4ai_route.py.
        "agentgateway_docker_crawl4ai_mcp_enabled": False,
        "agentgateway_docker_crawl4ai_mcp_url": "",
        "agentgateway_docker_crawl4ai_api_token": "",
        "agentgateway_docker_crawl4ai_allowed_callers": FACADE_DEFAULTS[
            "agentgateway_docker_facade_callers"
        ],
        # Claude Duet route off, so the pinned baseline is unchanged; the active
        # render is tested in test_duet_route.py.
        "agentgateway_docker_duet_active": False,
        "agentgateway_docker_vikunja_clerk_enabled": False,
        "agentgateway_docker_vikunja_clerk_api_token": "",
        "agentgateway_docker_vikunja_clerk_http_token": "",
        "agentgateway_docker_vikunja_clerk_port": 8004,
        "agentgateway_docker_vikunja_clerk_allowed_host": "mcp-vikunja-clerk:8004",
        "agentgateway_docker_nautobot_mcp_enabled": True,
        "agentgateway_docker_nautobot_read_token": "example-nautobot-token",
        "agentgateway_docker_nautobot_mcp_port": 8003,
        "agentgateway_docker_nautobot_openapi_enabled": False,
        "agentgateway_docker_a2a_targets": [
            {
                "name": "langgraph",
                "path_prefix": "/a2a/test/",
                "host": "http://langgraph.example.com:5000",
            }
        ],
        "ai_agents": roster,
        "ai_agent_owner": owners or {},
        "agentgateway_docker_roster_keys": roster_keys,
        "ai_callers": callers,
        "agentgateway_docker_a2a_allowed_tier": INVENTORY_VARS["agentgateway_docker_a2a_allowed_tier"],
        "agentgateway_docker_dify_mcp_targets": [],
        "agentgateway_docker_roster_a2a_targets": [],
        "agentgateway_docker_proxied_mcp_targets": [],
        "agentgateway_docker_signed_webhook_routes": [],
        "agentgateway_docker_hindsight_roster_tiers": roster_tiers,
        **FACADE_DEFAULTS,
        # Keep generic authorization fixtures independent of the role's live
        # facade default; its enabled-by-default case is tested separately.
        "agentgateway_docker_facade_enabled": False,
        "agentgateway_docker_facade_callers": [],
        **(extra or {}),
    }
    if "agentgateway_docker_agent_roster" not in context:
        context["agentgateway_docker_agent_roster"] = yaml.safe_load(
            ENV.from_string(ROLE_DEFAULTS["agentgateway_docker_agent_roster"]).render(**context)
        )
    derive_catalog(context)
    return ENV.from_string(TEMPLATE_SOURCE if template_source is None else template_source).render(**context)


def _routes(rendered: str) -> list[dict[str, Any]]:
    config = yaml.safe_load(rendered)
    assert isinstance(config, dict)
    return config["binds"][0]["listeners"][0]["routes"]


def _strip_default_mcp_route_auth(rendered: str) -> str:
    """Remove shared-route policies so the baseline covers the remaining render."""
    routes = _routes(rendered)
    for path in MCP_ROUTE_PATHS:
        policy = _route_for_path(routes, path)["policies"]
        expected = {"apiKey", "requestHeaderModifier"} if path == "/vikunja" else {"apiKey"}
        assert set(policy) == expected
        api_key = policy["apiKey"]
        assert api_key["mode"] == "optional"
        assert api_key["location"] == {"header": {"name": "X-Agent-Key"}}
        assert not api_key["keys"]
        if path == "/vikunja":
            assert policy["requestHeaderModifier"]["remove"] == FACADE_DEFAULTS[
                "agentgateway_docker_caller_credential_headers"
            ]

    normalized = rendered
    for path in MCP_ROUTE_PATHS:
        pattern = re.compile(
            rf"(?ms)(^    - matches:\n      - path:\n          exact: {re.escape(path)}\n)"
            r"      policies:\n.*?(?=      backends:\n)"
        )
        normalized, count = pattern.subn(r"\1", normalized, count=1)
        assert count == 1
    return normalized


def _route_for_path(routes: list[dict[str, Any]], path: str) -> dict[str, Any]:
    return next(route for route in routes if route["matches"][0]["path"].get("exact") == path)


@pytest.fixture(scope="module")
def baseline() -> str:
    return _strip_default_mcp_route_auth(_render())


def test_empty_roster_renders_the_existing_config_byte_for_byte(baseline: str) -> None:
    assert hashlib.sha256(baseline.encode()).hexdigest() == BASELINE_SHA256


def test_default_splunk_target_uses_the_verified_management_proxy() -> None:
    splunk = next(t for t in ROLE_DEFAULTS["agentgateway_docker_mcp_targets"] if t["name"] == "splunk")
    assert "tls_insecure" not in splunk
    host = ENV.from_string(ROLE_DEFAULTS["agentgateway_docker_splunk_mcp_host"]).render(
        lookup=lambda kind, key: "example.com" if (kind, key) == ("env", "PROXMOX_SUBDOMAIN") else ""
    )
    assert host.strip() == "https://splunk-mgmt.example.com/services/mcp"


def test_owned_route_requires_a_key_and_allows_only_its_owner(baseline: str) -> None:
    baseline_routes = _routes(baseline)
    routes = _routes(_render(AGENTS, {"splunk": "splunk-heimdall"}, KEYS))
    splunk = _route_for_path(routes, "/splunk")
    baseline_splunk = _route_for_path(baseline_routes, "/splunk")
    for path in MCP_ROUTE_PATHS:
        _route_for_path(routes, path).pop("policies")

    # A2A now authenticates these same callers; compare its keys separately.
    for route, baseline_route in zip(routes, baseline_routes):
        if "a2a" in route.get("policies", {}):
            assert route["policies"]["apiKey"]["keys"] == splunk["policies"]["apiKey"]["keys"]
            route["policies"]["apiKey"]["keys"] = baseline_route["policies"]["apiKey"]["keys"]
            assert route["policies"]["authorization"]["rules"] == [
                {"allow": 'apiKey.agent in ["splunk-heimdall", "other-agent"]'}
            ]
            route["policies"]["authorization"] = baseline_route["policies"]["authorization"]

    assert {key: value for key, value in splunk.items() if key != "policies"} == baseline_splunk
    policy = splunk["policies"]
    assert policy["apiKey"] == {
        "mode": "strict",
        "location": {"header": {"name": "X-Agent-Key"}},
        "keys": [
            {"key": KEYS["other_agent_agentgateway_key"], "metadata": {"agent": "other-agent"}},
            {"key": KEYS["splunk_heimdall_agentgateway_key"], "metadata": {"agent": "splunk-heimdall"}},
        ],
    }
    assert policy["authorization"] == {
        "rules": [{"allow": "apiKey.agent == 'splunk-heimdall'"}],
    }
    assert [route for route in routes if route is not splunk] == [
        route for route in baseline_routes if route is not baseline_splunk
    ]


def test_mcp_routes_validate_keys_when_present_by_default() -> None:
    assert ROLE_DEFAULTS["agentgateway_docker_mcp_route_auth_mode"] == "optional"
    routes = _routes(_render(AGENTS, {"splunk": "splunk-heimdall"}, KEYS))
    shared_keys = _route_for_path(routes, "/splunk")["policies"]["apiKey"]["keys"]

    for path in MCP_ROUTE_PATHS:
        api_key = _route_for_path(routes, path)["policies"]["apiKey"]
        assert api_key["mode"] == "optional"
        assert api_key["location"] == {"header": {"name": "X-Agent-Key"}}
        assert api_key["keys"] == shared_keys


def test_mcp_routes_render_strict_mode_when_selected() -> None:
    routes = _routes(
        _render(
            AGENTS,
            {"splunk": "splunk-heimdall"},
            KEYS,
            extra={"agentgateway_docker_mcp_route_auth_mode": "strict"},
        )
    )

    for path in MCP_ROUTE_PATHS:
        api_key = _route_for_path(routes, path)["policies"]["apiKey"]
        assert api_key["mode"] == "strict"
        assert api_key["location"] == {"header": {"name": "X-Agent-Key"}}


def test_staged_auth_mode_does_not_change_owned_hindsight_or_a2a_routes() -> None:
    from hindsight_acl_support import AGENTS as HINDSIGHT_AGENTS
    from hindsight_acl_support import KEYS as HINDSIGHT_KEYS
    from hindsight_acl_support import _hindsight_context

    extra = _hindsight_context()
    default_routes = _routes(
        _render(HINDSIGHT_AGENTS, {"splunk": "hermes-brain"}, HINDSIGHT_KEYS, extra=extra)
    )
    strict_routes = _routes(
        _render(
            HINDSIGHT_AGENTS,
            {"splunk": "hermes-brain"},
            HINDSIGHT_KEYS,
            extra={**extra, "agentgateway_docker_mcp_route_auth_mode": "strict"},
        )
    )

    assert _route_for_path(default_routes, "/splunk") == _route_for_path(strict_routes, "/splunk")
    default_hindsight = next(
        route
        for route in default_routes
        if route["matches"][0]["path"].get("pathPrefix") == "/hindsight"
        and route["policies"]["apiKey"]["location"]["header"]["name"] == "X-Agent-Key"
    )
    strict_hindsight = next(
        route
        for route in strict_routes
        if route["matches"][0]["path"].get("pathPrefix") == "/hindsight"
        and route["policies"]["apiKey"]["location"]["header"]["name"] == "X-Agent-Key"
    )
    assert default_hindsight == strict_hindsight
    default_a2a = next(
        route
        for route in default_routes
        if route["matches"][0]["path"].get("pathPrefix") == "/a2a/test/"
    )
    strict_a2a = next(
        route
        for route in strict_routes
        if route["matches"][0]["path"].get("pathPrefix") == "/a2a/test/"
    )
    assert default_a2a == strict_a2a


def test_nautobot_openapi_route_uses_the_staged_auth_mode() -> None:
    route_context = {
        "agentgateway_docker_nautobot_openapi_enabled": True,
        "agentgateway_docker_nautobot_openapi_schema_path": "/tmp/nautobot-openapi.json",
        "agentgateway_docker_nautobot_openapi_token_path": "/tmp/nautobot-token",
        "agentgateway_docker_nautobot_url": "",
    }
    for mode in ("optional", "strict"):
        routes = _routes(
            _render(
                AGENTS,
                {},
                KEYS,
                extra={**route_context, "agentgateway_docker_mcp_route_auth_mode": mode},
            )
        )
        nautobot = _route_for_path(routes, "/nautobot")
        assert nautobot["policies"]["apiKey"]["mode"] == mode
        assert nautobot["policies"]["apiKey"]["location"] == {"header": {"name": "X-Agent-Key"}}
