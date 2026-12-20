"""Notion egress follows the declared read-only leaf, and the Notion MCP server has its Node.js runtime."""

from pathlib import Path

import yaml
from jinja2.nativetypes import NativeEnvironment

from _isolated_egress_shared import _verify_isolated_proxy_policy, endpoint_store

ROOT = Path(__file__).resolve().parents[2]
ROLE = ROOT / "roles" / "hermes_agent"
EGRESS = ROOT / "inventory" / "group_vars" / "all" / "02-agent-egress.yml"


def test_notion_api_hostname_is_projected_only_for_identities_with_a_notion_leaf():
    egress = yaml.safe_load(EGRESS.read_text())
    task = next(
        entry for entry in yaml.safe_load((ROLE / "tasks/egress_domains.yml").read_text())
        if entry.get("name", "").startswith("Validate and project the Notion hostname")
    )
    environment = NativeEnvironment()
    environment.filters["bool"] = bool

    def host_keys(secret_paths, identity="fixture-agent"):
        context = {
            "ai_agents": {"fixture-agent": {"secret_paths": secret_paths}},
            "hermes_agent_id": identity,
        }
        declared = environment.from_string(
            task["vars"]["_hermes_agent_notion_declared"]
        ).render(**context)
        return environment.from_string(task["loop"]).render(
            _hermes_agent_notion_declared=declared,
        )

    assert egress["hermes_agent_notion_api_host"] == "api.notion.com"
    assert host_keys([]) == []
    assert host_keys(None) == []
    assert host_keys([{"service": "notion", "access": "ro"}], identity="hermes") == []
    assert host_keys([{"service": "firecrawl", "access": "ro"}]) == []
    assert host_keys([{"service": "notion", "access": "ro"}]) == ["hermes_agent_notion_api_host"]
    assert task["ansible.builtin.include_tasks"] == "egress_host.yml"


def test_nonisolated_notion_egress_is_scoped_to_declaring_roster_hosts(tmp_path, endpoint_store):
    _verify_isolated_proxy_policy(
        tmp_path, endpoint_store, "https://issues.example.test/mcp", True,
        ["squid"], "squid_group,localhost", prepared=False, rendered=True, notion=True,
    )


def test_node_runtime_is_installed_when_the_notion_mcp_server_is_enabled():
    install = next(
        entry for entry in yaml.safe_load((ROLE / "tasks/script_deploys.yml").read_text())
        if entry.get("ansible.builtin.apt", {}).get("name") == ["nodejs", "npm"]
    )
    assert "hermes_agent_notion_mcp_enabled | bool" in install["when"]
