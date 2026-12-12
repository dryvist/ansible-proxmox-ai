"""Keep direct LiteLLM and gateway Crawl4AI tool policies aligned."""

import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tests/agentgateway_docker"))

from test_authz_render import ENV, _render, _route_for_path, _routes  # noqa: E402


def test_crawl4ai_direct_tools_match_the_gateway_route_allowlist() -> None:
    shared_tools = yaml.safe_load(
        (REPO_ROOT / "inventory/group_vars/all/03-mcp-tools.yml").read_text()
    )["crawl4ai_mcp_allowed_tools"]
    router_defaults = yaml.safe_load(
        (REPO_ROOT / "roles/llm_router/defaults/main/80-mcp.yml").read_text()
    )
    direct_tools = yaml.safe_load(
        ENV.from_string(router_defaults["llm_router_mcp_crawl4ai_allowed_tools"])
        .render(crawl4ai_mcp_allowed_tools=shared_tools)
    )
    direct_template = (
        REPO_ROOT / "roles/llm_router/templates/mcp-servers.yaml.j2"
    ).read_text()
    gateway_route = _route_for_path(
        _routes(
            _render(
                extra={
                    "crawl4ai_mcp_allowed_tools": shared_tools,
                    "agentgateway_docker_crawl4ai_mcp_enabled": True,
                    "agentgateway_docker_crawl4ai_mcp_url": "https://crawl4ai.example.test/mcp/sse",
                    "agentgateway_docker_crawl4ai_api_token": "fixture-token",
                }
            )
        ),
        "/crawl4ai",
    )
    gateway_rules = gateway_route["policies"]["mcpAuthorization"]["rules"]
    gateway_tools = [
        rule["allow"].removeprefix('mcp.tool.name == "').removesuffix('"')
        for rule in gateway_rules
    ]

    assert "allowed_tools: {{ llm_router_mcp_crawl4ai_allowed_tools | to_json }}" in direct_template
    assert direct_tools == shared_tools
    assert direct_tools == gateway_tools
