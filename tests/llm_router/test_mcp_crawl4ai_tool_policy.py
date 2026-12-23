"""The router's Crawl4AI entry exposes only the page-to-markdown tool."""

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_router_crawl4ai_entry_allows_only_md() -> None:
    allowed = yaml.safe_load(
        (REPO_ROOT / "inventory/group_vars/all/03-mcp-tools.yml").read_text()
    )["crawl4ai_mcp_allowed_tools"]
    router_defaults = yaml.safe_load(
        (REPO_ROOT / "roles/llm_router/defaults/main/80-mcp.yml").read_text()
    )
    template = (
        REPO_ROOT / "roles/llm_router/templates/mcp-servers.yaml.j2"
    ).read_text()

    assert allowed == ["md"]
    # LiteLLM reads an empty list as "every tool", so the default falls back to the one reader tool.
    assert router_defaults["llm_router_mcp_crawl4ai_allowed_tools"] == (
        "{{ crawl4ai_mcp_allowed_tools | default(['md'], true) }}"
    )
    assert "allowed_tools: {{ llm_router_mcp_crawl4ai_allowed_tools | to_json }}" in template
