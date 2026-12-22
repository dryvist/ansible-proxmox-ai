"""The Bambuddy MCP server lets an agent queue a print, never start one."""

from test_owned_mcp_servers import _config_context, _mcp_servers
from test_profile_contract import _jinja_env


def test_bambuddy_mcp_offers_no_tool_that_starts_a_print() -> None:
    context = _config_context("example-agent")
    template = _jinja_env().get_template("config.yaml.j2")
    assert "bambuddy" not in _mcp_servers(template.render(**context))
    context["hermes_agent_bambuddy_mcp_enabled"] = True
    server = _mcp_servers(template.render(**context))["bambuddy"]
    assert server["url"] == "${BAMBUDDY_MCP_URL}"
    assert server["headers"] == {"Authorization": "Bearer ${BAMBUDDY_MCP_TOKEN}"}
    tools = server["tools"]["include"]
    assert "add_to_queue" in tools
    assert not [tool for tool in tools if tool.startswith(("start_", "print_", "dispatch_", "reprint_"))]
