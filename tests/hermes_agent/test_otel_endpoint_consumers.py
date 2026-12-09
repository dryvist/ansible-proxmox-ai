"""ai_orchestration_otel_endpoint reaches every consumer that exports to it.

The shared OTLP endpoint is set once, in inventory/group_vars/all/00-core.yml. Each
consumer below is rendered with a sentinel in its place, and the sentinel must
come out the other end. A consumer that drops the endpoint, or hard-codes its
own, fails here instead of in a trace that never arrives.

Consumers take the endpoint two ways. Some templates read it directly; the rest
read a role default that is itself "{{ ai_orchestration_otel_endpoint }}". For
those the default is rendered first, so a default replaced by a literal is caught.
"""

from __future__ import annotations

from collections import defaultdict

import pytest
import yaml

from _role_files import template_text
from _shell_harness_shared import ROLES, defaults_of, render

SENTINEL = "http://otel-sentinel.test.invalid:4318"

CONSUMERS = [
    pytest.param("llm_router", "litellm.env.j2", None, id="llm_router"),
    pytest.param("agent_exec", "otel_bootstrap.py.j2", None, id="agent_exec"),
    pytest.param("dify_docker", "docker-compose.yml.j2", "dify_docker_otel_endpoint", id="dify_docker"),
    pytest.param(
        "langgraph_docker", "otel_bootstrap.py.j2", "langgraph_docker_otel_endpoint", id="langgraph_docker"
    ),
    pytest.param(
        "hindsight_docker", "docker-compose.yml.j2", "hindsight_docker_otel_endpoint", id="hindsight_docker"
    ),
    pytest.param("open_webui", "open-webui.env.j2", "open_webui_otel_endpoint", id="open_webui"),
    pytest.param(
        "agentgateway_docker",
        "config.yaml.j2",
        "agentgateway_docker_otlp_endpoint",
        id="agentgateway_docker",
    ),
]


# Derived defaults a plain render cannot evaluate: llm_router's model lists
# (projections of the llm-models.d registry), its per-identity bearers (built
# from inventory hostvars) and agentgateway's roster key,
# tier and bank maps, its MCP catalog (every target resolves to an empty
# block) and its Duet switch (derived from that catalog; off, so the Duet
# partial renders nothing). The endpoint line depends on none, so they render
# empty.
REGISTRY_PROJECTIONS = {
    "llm_router_openrouter_models": [],
    "llm_router_opencode_models": [],
    "llm_router_hermes_cloud_models_credentialed": [],
    "_llm_router_m_hermes_cloud_models_credentialed": [],
    "_llm_router_m_resolved_credentials": {},
    "llm_router_hermes_identity_bearers": {},
    "llm_router_hermes_job_tag_map": {},  # set_fact in tasks/load-hermes-cron-tags.yml
    "agentgateway_docker_roster_keys": {},
    "agentgateway_docker_roster_a2a_targets": [],
    "agentgateway_docker_hindsight_roster_tiers": {},
    "agentgateway_docker_hindsight_agent_banks": {},
    "agentgateway_docker_mcp_catalog": [],
    "agentgateway_docker_mcp_catalog_by_name": defaultdict(lambda: {"target": {}, "allowed_tools": []}),
    "agentgateway_docker_duet_active": False,
}


@pytest.mark.parametrize(("role", "template", "default"), CONSUMERS)
def test_consumer_carries_the_orchestration_endpoint(role: str, template: str, default: str | None) -> None:
    defaults = defaults_of(role)
    context = {
        **defaults,
        **REGISTRY_PROJECTIONS,
        "ansible_managed": "test render",
        "ai_orchestration_otel_endpoint": SENTINEL,
    }
    if default is not None:
        context[default] = render(defaults[default], {"ai_orchestration_otel_endpoint": SENTINEL})
    rendered = render(template_text(ROLES / role, template), context, lenient=True)
    assert SENTINEL in rendered, f"{role}/{template} does not carry ai_orchestration_otel_endpoint"
