"""Render the agentgateway role's templates and catalog defaults the way a play does."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Any

import jinja2
import yaml
from ansible.plugins.filter.core import FilterModule
from ansible.plugins.test.core import TestModule as AnsibleTestModule

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULTS_DIR = REPO_ROOT / "roles/agentgateway_docker/defaults/main"
TEMPLATE = REPO_ROOT / "roles/agentgateway_docker/templates/config.yaml.j2"

ENV = jinja2.Environment(
    loader=jinja2.FileSystemLoader(TEMPLATE.parent),
    undefined=jinja2.StrictUndefined,
    trim_blocks=True,
)
ENV.filters.update(FilterModule().filters())
ENV.tests.update(AnsibleTestModule().tests())
# Mirror Ansible's undef(hint) global: rendering the result raises with the hint.
ENV.globals["undef"] = lambda hint="": jinja2.StrictUndefined(hint=hint)
ROLE_DEFAULTS: dict[str, Any] = {}
for defaults_file in sorted(path for path in DEFAULTS_DIR.iterdir() if path.is_file()):
    ROLE_DEFAULTS.update(yaml.safe_load(defaults_file.read_text()))

# dryvist.homelab.agent_callers' app login rows, as the shared role publishes them.
APP_LOGINS = yaml.safe_load((REPO_ROOT / "tests/fixtures/agent_app_logins.yml").read_text())["agent_callers_app_logins"]

# Inputs the MCP catalog and the Duet route read, at their unseeded values; a
# test seeds any of them through `extra`.
CATALOG_INPUTS = {
    "agent_callers_app_logins": APP_LOGINS,
    "openbao_secrets_by_domain": {},
    "agentgateway_docker_roster_keys": {},
    "agentgateway_docker_vikunja_url": "https://vikunja.example.com/api/v1",
    "agentgateway_docker_zammad_url": "",
    "agentgateway_docker_agentmail_key": "",
    "agentgateway_docker_homebox_read_token": "",
    "agentgateway_docker_homebox_mcp_enabled": True,
    "agentgateway_docker_mcp_catalog_duet_flags": ROLE_DEFAULTS["agentgateway_docker_mcp_catalog_duet_flags"],
    **{
        name: ROLE_DEFAULTS[name]
        for name in (
            "agentgateway_docker_proxied_mcp_secrets_path",
            "agentgateway_docker_nautobot_openapi_schema_path",
            "agentgateway_docker_nautobot_openapi_token_path",
            "agentgateway_docker_zammad_mcp_port",
            "agentgateway_docker_homebox_mcp_port",
            "agentgateway_docker_victoriametrics_mcp_port",
            "agentgateway_docker_agentmail_mcp_url",
            "agentgateway_docker_agentmail_denied_tools",
        )
    },
}
# Role defaults a play derives from the inputs, in dependency order.
CATALOG_DERIVED = (
    "agentgateway_docker_duet_opt_out_services",
    "agentgateway_docker_duet_app_tokens",
    "agentgateway_docker_zammad_mcp_token",
    "agentgateway_docker_vikunja_native_mcp_url",
    "agentgateway_docker_mcp_catalog",
    "agentgateway_docker_mcp_catalog_by_name",
    "agentgateway_docker_duet_entries",
    "agentgateway_docker_duet_tool_rule",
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
    return context
