"""The /homebox route: inert until HOMEBOX_MCP_TOKEN is seeded (the catalog
entry and sidecar render nothing without it), the FastMCP sidecar dials the
Homebox v1 API, and the server itself is the read-only boundary — a Homebox
API key is always full-access, so its HTTP helper refuses every non-GET method,
the get-by-id tools refuse non-UUID ids before any request, and every tool
maps to one GET path."""

from __future__ import annotations

import ast
import asyncio
import importlib.util
import sys
import types
from pathlib import Path
from typing import Any
from unittest import mock

import pytest
from test_authz_render import ENV, ROLE_DEFAULTS, _render, _route_for_path, _routes
from test_sidecar_dependencies import EXAMPLE_VALUES, COMPOSE_TEMPLATE, _services

REPO_ROOT = Path(__file__).resolve().parents[2]
SERVER = REPO_ROOT / "roles/agentgateway_docker/files/mcp_homebox_server.py"
TOKEN = "example-homebox-token"
ON = {"agentgateway_docker_homebox_read_token": TOKEN}

# Every tool the sidecar exposes, and the static prefix of the v1 path it
# reads. Writes (create/update/delete) have no tool and no path here.
TOOLS = {
    "search_items": "/api/v1/entities",
    "get_item": "/api/v1/entities/",
    "list_locations": "/api/v1/entities/tree",
    "get_location": "/api/v1/entities/",
    "list_tags": "/api/v1/tags",
    "group_statistics": "/api/v1/groups/statistics",
}


def _compose_text(extra: dict[str, Any]) -> str:
    return ENV.from_string(COMPOSE_TEMPLATE.read_text()).render(
        {**ROLE_DEFAULTS, **EXAMPLE_VALUES, **extra}
    )


def test_route_is_inert_while_the_token_is_empty() -> None:
    # ROLE_DEFAULTS keep the whole-config render byte-for-byte unchanged: the
    # unseeded route block emits nothing (pinned by BASELINE_SHA256 in
    # test_authz_render.py) and no /homebox route exists.
    config = _render()
    assert ROLE_DEFAULTS["agentgateway_docker_homebox_read_token"].startswith(
        "{{ (bao_local_llm_secrets"
    ), "the token default must stay bao-first with an env fallback"
    assert "/homebox" not in [
        route["matches"][0]["path"].get("exact")
        for route in _routes(config)
        if "path" in route["matches"][0]
    ]
    assert "mcp-homebox" not in _services({"agentgateway_docker_homebox_read_token": ""})


def test_seeded_route_dials_the_sidecar_over_the_compose_network() -> None:
    route = _route_for_path(_routes(_render(extra=ON)), "/homebox")
    target = route["backends"][0]["mcp"]["targets"][0]

    assert target == {
        "name": "homebox",
        "mcp": {
            "host": f"http://mcp-homebox:{ROLE_DEFAULTS['agentgateway_docker_homebox_mcp_port']}/mcp/",
        },
    }
    assert route["policies"]["apiKey"]["mode"] == ROLE_DEFAULTS["agentgateway_docker_mcp_route_auth_mode"]
    assert route["policies"]["apiKey"]["location"] == {"header": {"name": "X-Agent-Key"}}


def test_seeded_sidecar_holds_the_token_in_its_own_env_file_only() -> None:
    text = _compose_text(ON)
    services = _services(ON)
    sidecar = services["mcp-homebox"]

    assert sidecar["environment"] == {
        "FASTMCP_SERVER_HOST": "0.0.0.0",
        "FASTMCP_SERVER_PORT": str(ROLE_DEFAULTS["agentgateway_docker_homebox_mcp_port"]),
        "HOMEBOX_URL": EXAMPLE_VALUES["agentgateway_docker_homebox_url"],
    }
    assert sidecar["env_file"] == [EXAMPLE_VALUES["agentgateway_docker_homebox_legacy_env_file"]]
    # The env file task writes it at 0600; the token itself never enters the
    # rendered Compose document.
    assert TOKEN not in text


def test_catalog_gate_needs_the_enabled_flag_not_just_the_token() -> None:
    # docker-compose.yml.j2 and tasks/main.yml gate the homebox sidecar on the
    # enabled flag AND the token; the catalog row obeys the same two
    # conditions — with the flag off, the token alone must not bring the
    # catalog entry (and with it the /homebox route) back.
    config = _render(extra={**ON, "agentgateway_docker_homebox_mcp_enabled": False})
    assert "/homebox" not in [
        route["matches"][0]["path"].get("exact")
        for route in _routes(config)
        if "path" in route["matches"][0]
    ]


@pytest.fixture(scope="module")
def server() -> Any:
    """The sidecar module with httpx and fastmcp stubbed: these tests execute
    only the helper's guard, never the event loop or a network client."""
    fastmcp = types.ModuleType("fastmcp")

    class _StubMCP:
        def __init__(self, name: str) -> None:
            self.name = name
            self.registered: dict[str, Any] = {}

        def tool(self, fn: Any) -> Any:
            self.registered[fn.__name__] = fn
            return fn

        def run(self, **kwargs: Any) -> None:  # pragma: no cover - never called
            raise AssertionError("the test stub must not serve")

    fastmcp.FastMCP = _StubMCP
    httpx = types.ModuleType("httpx")

    class _StubAsyncClient:
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            raise AssertionError("client constructed — the guard must refuse before any HTTP")

    httpx.AsyncClient = _StubAsyncClient

    saved = {name: sys.modules.get(name) for name in ("fastmcp", "httpx")}
    sys.modules["fastmcp"] = fastmcp
    sys.modules["httpx"] = httpx
    try:
        spec = importlib.util.spec_from_file_location("mcp_homebox_server_under_test", SERVER)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        for name, old in saved.items():
            if old is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = old
    return module


@pytest.mark.parametrize("method", ["POST", "PUT", "PATCH", "DELETE"])
def test_helper_refuses_every_write_method(server: Any, method: str) -> None:
    with pytest.raises(ValueError, match="read-only"):
        asyncio.run(server._read(method, "/api/v1/entities"))


def test_get_alone_passes_the_guard(server: Any) -> None:
    # GET reaches the (stubbed) client; the stub's AssertionError proves the
    # refusal above fired before any HTTP for every other method.
    with pytest.raises(AssertionError):
        asyncio.run(server._read("GET", "/api/v1/entities"))


# A Homebox id is a UUID; anything else must be refused before it can shape
# the URL path — "/", "?", "#", or whitespace would otherwise steer the call
# to a different authenticated GET endpoint than the tool names.
BAD_IDS = ["../users/self", "x?y", "a/b", "", " ", "not-a-uuid"]
VALID_ID = "e2ea7eb1-6b1e-4a36-a6b5-8a39faeb2f32"
ID_TOOLS = {"get_item": "/api/v1/entities/", "get_location": "/api/v1/entities/"}


@pytest.mark.parametrize("tool_name", list(ID_TOOLS))
@pytest.mark.parametrize("bad_id", BAD_IDS)
def test_bad_ids_are_refused_before_any_http(server: Any, tool_name: str, bad_id: str) -> None:
    with mock.patch.object(server.httpx, "AsyncClient") as client:
        with pytest.raises(ValueError, match="UUID"):
            asyncio.run(getattr(server, tool_name)(bad_id))
    client.assert_not_called()


@pytest.mark.parametrize(("tool_name", "prefix"), list(ID_TOOLS.items()))
def test_valid_uuid_reaches_the_expected_path(
    server: Any, monkeypatch: pytest.MonkeyPatch, tool_name: str, prefix: str
) -> None:
    monkeypatch.setenv("HOMEBOX_URL", "https://homebox.example.com")
    monkeypatch.setenv("HOMEBOX_READ_TOKEN", TOKEN)
    resp = mock.MagicMock()
    resp.json.return_value = {"id": VALID_ID}
    http = mock.MagicMock()
    http.get = mock.AsyncMock(return_value=resp)
    client = mock.MagicMock()
    client.__aenter__.return_value = http
    with mock.patch.object(server.httpx, "AsyncClient", mock.MagicMock(return_value=client)):
        result = asyncio.run(getattr(server, tool_name)(VALID_ID))

    assert result == {"id": VALID_ID}
    http.get.assert_awaited_once_with(
        f"https://homebox.example.com{prefix}{VALID_ID}",
        headers={"Authorization": f"Bearer {TOKEN}"},
        params=None,
    )


def test_every_registered_tool_is_exposed(server: Any) -> None:
    assert set(server.mcp.registered) == set(TOOLS)


def _static_path(node: ast.expr) -> str:
    """The literal prefix of a path argument: a plain constant or an f-string
    that starts with one (the /api/v1/ segment must be static)."""
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.JoinedStr) and isinstance(node.values[0], ast.Constant):
        return node.values[0].value
    raise AssertionError(f"tool path is not a static /api/v1 literal: {ast.dump(node)}")


def test_every_tool_maps_to_one_get_path() -> None:
    tree = ast.parse(SERVER.read_text())
    found: dict[str, str] = {}
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if not any(getattr(decorator, "attr", None) == "tool" for decorator in node.decorator_list):
            continue
        calls = [
            call
            for call in ast.walk(node)
            if isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "_read"
        ]
        assert calls, f"tool {node.name} never goes through the _read guard"
        for call in calls:
            assert call.args[0].value == "GET", f"{node.name} issues {call.args[0].value}"
        found[node.name] = _static_path(calls[0].args[1])

    assert found == TOOLS
