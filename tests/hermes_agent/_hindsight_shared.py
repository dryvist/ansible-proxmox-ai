"""Shared helpers for the Hermes Hindsight contract checks."""

from __future__ import annotations

import json
import re
from pathlib import Path

from jinja2 import Environment, StrictUndefined, Undefined
import yaml

from _role_files import role_defaults, role_tasks

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "hermes_agent"


def _task(name: str) -> dict:
    return next(task for task in role_tasks(ROLE_ROOT) if task.get("name") == name)


def _verify_task(name: str) -> dict:
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "verify.yml").read_text())
    return next(task for task in tasks[0]["block"] if task.get("name") == name)


def _render_hindsight_config_text(
    agent_id: str,
    *,
    mode: str = "local_external",
    include_api_key: bool = True,
    gateway_key: str = "",
    trust_tier: str = "trusted",
    profile_bank_id: str | None = None,
    locked: bool = False,
    template_source: str | None = None,
) -> str:
    source = template_source or (
        ROLE_ROOT / "templates" / "hindsight-config.json.j2"
    ).read_text()
    defaults = role_defaults(ROLE_ROOT)
    env = Environment(autoescape=False, undefined=StrictUndefined)
    env.filters["to_json"] = json.dumps
    env.filters["regex_replace"] = lambda value, pattern, replacement: re.sub(
        pattern, replacement, value
    )

    def mandatory(value, message):
        if isinstance(value, Undefined) or not str(value).strip():
            raise ValueError(message)
        return value

    env.filters["mandatory"] = mandatory
    env.filters["bool"] = bool
    gateway_key_field = agent_id.replace("-", "_") + "_agentgateway_key"
    context = {
        "ansible_managed": "managed",
        "hermes_agent_id": agent_id,
        "hermes_agent_is_isolated": False,
        "hermes_agent_capabilities": defaults["hermes_agent_capabilities_by_identity"].get(agent_id, {}),
        "hermes_agent_memory_mode": mode,
        "hermes_agent_memory_api_url": "https://hindsight.example.test",
        "hermes_agent_memory_api_key": "fixture-hindsight-api-key",
        "hermes_agent_docs_mcp_url": "https://mcp.example.test/docs",
        "hermes_agent_bao": {gateway_key_field: gateway_key} if gateway_key else {},
        "ai_agent_gateway_key_fields": {agent_id: gateway_key_field},
        "ai_callers": {agent_id: {"trust_tier": trust_tier}},
        "hermes_agent_model_base_url": "https://llm.example.test/v1",
        "hermes_agent_memory_llm_model": "fixture-model",
        "hermes_agent_profile_locked": locked,
        "hermes_agent_locked_memory_recall_max_tokens": defaults[
            "hermes_agent_locked_memory_recall_max_tokens"
        ],
    }
    context["hermes_agent_memory_bank_id"] = env.from_string(
        str(defaults["hermes_agent_memory_bank_id"])
    ).render(**context)
    if not include_api_key:
        context.pop("hermes_agent_memory_api_key")
    if profile_bank_id is not None:
        context["hermes_agent_profile_memory_bank_id"] = profile_bank_id

    for name in (
        "hermes_agent_memory_gateway_key_field",
        "hermes_agent_memory_gateway_key",
        "hermes_agent_memory_gateway_tier",
        "hermes_agent_memory_gateway_api_url",
        "hermes_agent_memory_gateway_bank_id",
        "hermes_agent_hindsight_config_api_url",
        "hermes_agent_hindsight_config_api_key",
        "hermes_agent_hindsight_config_bank_id",
    ):
        context[name] = env.from_string(str(defaults[name])).render(**context)

    rendered = env.from_string(source).render(**context)
    return rendered


def _render_hindsight_config(
    agent_id: str,
    *,
    mode: str = "local_external",
    include_api_key: bool = True,
    gateway_key: str = "",
    trust_tier: str = "trusted",
    profile_bank_id: str | None = None,
    locked: bool = False,
) -> dict:
    return json.loads(
        _render_hindsight_config_text(
            agent_id,
            mode=mode,
            include_api_key=include_api_key,
            gateway_key=gateway_key,
            trust_tier=trust_tier,
            profile_bank_id=profile_bank_id,
            locked=locked,
        )
    )
