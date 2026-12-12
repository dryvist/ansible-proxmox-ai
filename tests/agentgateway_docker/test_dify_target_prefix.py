"""A Dify app named like a sidecar keeps a distinct catalog name and route."""

from __future__ import annotations

from catalog_render import derive_catalog
from test_authz_render import _render, _route_for_path, _routes
from test_dify_mcp_targets import _targets_from_reads


def test_vikunja_clerk_app_has_unique_dify_catalog_name_and_separate_route() -> None:
    dify_url = "https://dify.example.test/mcp/server/vikunja-clerk/mcp"
    targets = _targets_from_reads(
        [{"item": "vikunja-clerk", "status": 200, "json": {"data": {"data": {"url": dify_url}}}}]
    )
    catalog_context = derive_catalog(
        {
            "agentgateway_docker_mcp_targets": [],
            "agentgateway_docker_proxied_mcp_targets": [],
            "agentgateway_docker_qdrant_mcp_enabled": False,
            "agentgateway_docker_qdrant_memory_mcp_api_key": "",
            "agentgateway_docker_qdrant_mcp_port": 8000,
            "agentgateway_docker_docs_mcp_enabled": False,
            "agentgateway_docker_qdrant_api_key": "",
            "agentgateway_docker_docs_mcp_port": 8001,
            "agentgateway_docker_vikunja_mcp_enabled": False,
            "agentgateway_docker_vikunja_read_token": "",
            "agentgateway_docker_vikunja_mcp_port": 8002,
            "agentgateway_docker_vikunja_clerk_enabled": True,
            "agentgateway_docker_vikunja_clerk_api_token": "fixture-api-token",
            "agentgateway_docker_vikunja_clerk_http_token": "x" * 64,
            "agentgateway_docker_vikunja_clerk_port": 8004,
            "agentgateway_docker_crawl4ai_mcp_enabled": False,
            "agentgateway_docker_crawl4ai_mcp_url": "",
            "agentgateway_docker_crawl4ai_api_token": "",
            "agentgateway_docker_nautobot_read_token": "",
            "agentgateway_docker_nautobot_openapi_enabled": False,
            "agentgateway_docker_nautobot_mcp_enabled": False,
            "agentgateway_docker_dify_mcp_targets": targets,
        }
    )
    catalog = catalog_context["agentgateway_docker_mcp_catalog"]
    catalog_names = [entry["name"] for entry in catalog]
    assert len(catalog_names) == len(set(catalog_names))
    catalog_by_name = {entry["name"]: entry for entry in catalog}
    assert catalog_by_name["vikunja-clerk"]["target"]["mcp"]["host"] == (
        "http://mcp-vikunja-clerk:8004/mcp"
    )
    assert catalog_by_name["dify-vikunja-clerk"]["target"]["mcp"]["host"] == dify_url

    rendered = _render(
        extra={
            "agentgateway_docker_dify_mcp_targets": targets,
            "agentgateway_docker_vikunja_clerk_enabled": True,
            "agentgateway_docker_vikunja_clerk_api_token": "fixture-api-token",
            "agentgateway_docker_vikunja_clerk_http_token": "x" * 64,
            "agentgateway_docker_vikunja_clerk_port": 8004,
        }
    )
    routes = _routes(rendered)
    sidecar = _route_for_path(routes, "/vikunja-clerk")
    dify = _route_for_path(routes, "/agents/dify-vikunja-clerk")
    assert sidecar["backends"][0]["mcp"]["targets"][0]["mcp"]["host"] == (
        "http://mcp-vikunja-clerk:8004/mcp"
    )
    assert dify["backends"][0]["mcp"]["targets"][0]["mcp"]["host"] == dify_url
