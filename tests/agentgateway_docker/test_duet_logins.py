"""Claude Duet's own app logins: one per Duet row of dryvist.homelab's
agent_callers_app_logins, read from that row's agent-tier leaf, set as a bearer on the
row's login_target (Vikunja's native MCP) or held by a sidecar (Zammad)."""

from __future__ import annotations

from typing import Any

import yaml
from catalog_render import APP_LOGINS
from test_duet_route import (
    ACCESS,
    CREDENTIAL_HEADERS,
    ON,
    ROLE_DEFAULTS,
    VIKUNJA_DUET_URL,
    VIKUNJA_TOKEN,
    ZAMMAD_TOKEN,
    ZAMMAD_URL,
    _default,
    _duet_route,
    _per_path_target,
    _targets,
)
from test_sidecar_dependencies import _services


def _opt_out_services(catalog_rows: list[dict[str, Any]]) -> list[str]:
    rendered = _default(
        "agentgateway_docker_duet_opt_out_services",
        agentgateway_docker_mcp_targets=catalog_rows,
        agentgateway_docker_proxied_mcp_targets=[],
        agentgateway_docker_mcp_catalog_duet_flags=ROLE_DEFAULTS[
            "agentgateway_docker_mcp_catalog_duet_flags"
        ],
    )
    return yaml.safe_load(rendered)


def _app_tokens(
    logins: list[dict[str, Any]], leaves: dict[str, Any], catalog_rows: list[dict[str, Any]] | None = None
) -> dict[str, str]:
    opt_out_services = _opt_out_services(catalog_rows or [])
    rendered = _default(
        "agentgateway_docker_duet_app_tokens",
        agent_callers_app_logins=logins,
        openbao_secrets_by_domain=leaves,
        agentgateway_docker_duet_opt_out_services=opt_out_services,
    )
    return yaml.safe_load(rendered)


def test_duet_logins_come_from_the_shared_app_login_rows_trimmed() -> None:
    leaves = {
        "app-agent-vikunja-duet": {"VIKUNJA_AGENT_DUET_TOKEN": VIKUNJA_TOKEN + "\n"},
        "app-agent-zammad-duet": {"ZAMMAD_AGENT_DUET_TOKEN": ZAMMAD_TOKEN},
        # Another agent's login on the same app is never Duet's.
        "app-agent-vikunja-write": {"VIKUNJA_AGENT_WRITE_TOKEN": "example-write-token"},
        "app-agent-zammad-write": {"ZAMMAD_AGENT_WRITE_TOKEN": " "},
    }

    assert {row["app"] for row in APP_LOGINS if row["agent"] == "duet"} == {"vikunja", "zammad"}
    # Only Duet's own logins count, and a blank one would be left out.
    assert _app_tokens(APP_LOGINS, leaves) == {"vikunja": VIKUNJA_TOKEN, "zammad": ZAMMAD_TOKEN}
    assert _app_tokens(APP_LOGINS, {}) == {}
    assert _app_tokens([], leaves) == {}


def test_a_new_app_login_reaches_duet_with_no_edit() -> None:
    row = {"app": "example", "agent": "duet", "tier": "example-duet", "token_field": "EXAMPLE_AGENT_DUET_TOKEN"}
    leaves = {"app-agent-example-duet": {"EXAMPLE_AGENT_DUET_TOKEN": "example-token"}}

    assert _app_tokens([*APP_LOGINS, row], leaves) == {"example": "example-token"}


def test_opted_out_catalog_row_removes_its_login_and_route_entry() -> None:
    catalog_rows = [
        {
            "name": "splunk",
            "host": "https://splunk.example.com/services/mcp",
            "tls_insecure": True,
            "duet": False,
        },
        {"name": "context7", "host": "https://context7.example.com/mcp", "tls_insecure": False},
        {"name": "zammad", "host": "https://zammad.example.com/mcp", "tls_insecure": False, "duet": False},
    ]
    leaves = ON["openbao_secrets_by_domain"]
    original_tokens = _app_tokens(APP_LOGINS, leaves)
    tokens = _app_tokens(APP_LOGINS, leaves, catalog_rows)
    opted_out = _opt_out_services(catalog_rows)

    assert tokens == {name: token for name, token in original_tokens.items() if name != "zammad"}
    assert "zammad" not in tokens
    assert (
        _default(
            "agentgateway_docker_zammad_mcp_token",
            agentgateway_docker_duet_app_tokens={"zammad": ZAMMAD_TOKEN},
            agentgateway_docker_duet_opt_out_services=opted_out,
        )
        == ""
    )

    before = _targets(_duet_route(ON))
    after = _targets(_duet_route({**ON, "agentgateway_docker_mcp_targets": catalog_rows}))
    assert after == {name: target for name, target in before.items() if name != "zammad"}


def test_vikunja_login_target_is_the_native_mcp_endpoint_on_the_same_vhost() -> None:
    assert _default(
        "agentgateway_docker_vikunja_native_mcp_url",
        agentgateway_docker_vikunja_url="https://vikunja.example.com/api/v1\n",
    ) == VIKUNJA_DUET_URL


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

    assert (
        _default(
            "agentgateway_docker_zammad_mcp_token",
            agentgateway_docker_duet_app_tokens=tokens,
            agentgateway_docker_duet_opt_out_services=_opt_out_services([]),
        )
        == ZAMMAD_TOKEN
    )
    assert (
        _default(
            "agentgateway_docker_zammad_mcp_token",
            agentgateway_docker_duet_app_tokens={},
            agentgateway_docker_duet_opt_out_services=_opt_out_services([]),
        )
        == ""
    )
