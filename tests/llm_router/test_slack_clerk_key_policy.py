"""Caller policy for the gated Slack clerk profiles."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import jinja2
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tests" / "hermes_agent"))
from _shell_harness_shared import defaults_of, render  # noqa: E402

ROUTER = defaults_of("llm_router")
HERMES = defaults_of("hermes_agent")
SLACK_MODELS = {
    "agent-slack-clerk",
    "agent-slack-clerk-workstation",
    "agent-slack-clerk-hermes",
    "agent-slack-clerk-pepper",
    "agent-slack-clerk-openhands",
    "agent-slack-clerk-jobs",
}


def _policy() -> dict:
    value = ROUTER["llm_router_slack_clerk_key_policy"]
    if isinstance(value, str):
        value = yaml.safe_load(render(value, dict(ROUTER), lenient=True))
    elif isinstance(value, dict):
        value = {
            key: yaml.safe_load(render(item, dict(ROUTER), lenient=True))
            if isinstance(item, str) and "{{" in item
            else item
            for key, item in value.items()
        }
    return value


def _render_profile_models(key_enabled: bool, variants_enabled: bool) -> str:
    profiles = [profile for profile in HERMES["hermes_agent_profiles"] if profile.get("locked")]
    secrets = {
        "hermes_" + profile["name"].replace("-", "_") + "_api_server_key": "profile-key-placeholder"
        for profile in profiles
        if profile.get("locked")
    }
    context = {
        **ROUTER,
        "hermes_agent_profiles": profiles,
        "llm_router_hermes_agents": {"hermes-agent": {"api_url": "https://hermes.invalid/v1"}},
        "llm_router_hermes_agent_identities": {},
        "llm_router_hermes_identity_bearers": {},
        "bao_apps_secrets": secrets,
        "llm_router_priority_tiers": [],
        "llm_router_hermes_agent_timeout": 60,
        "llm_router_hermes_agent_context_window": 8192,
        "llm_router_acceptance_candidates_enabled": False,
        "llm_router_hermes_slack_clerk_key_enabled": key_enabled,
        "llm_router_hermes_slack_clerk_variants_enabled": variants_enabled,
    }
    context["lookup"] = lambda plugin, name, default=False: context.get(name, default)
    template = (REPO_ROOT / "roles/llm_router/templates/model-list-hermes-agents.yaml.j2").read_text(
        encoding="utf-8"
    )
    env = jinja2.Environment(undefined=jinja2.StrictUndefined)
    env.filters.update(
        {
            "regex_replace": lambda value, pattern, replacement: re.sub(pattern, replacement, str(value)),
            "to_json": lambda value: json.dumps(
                list(value) if not isinstance(value, (dict, list, tuple, str, bytes)) else value
            ),
            "bool": lambda value: str(value).lower() in {"1", "true", "yes", "on"},
        }
    )
    return env.from_string(template).render(**context)


def _render_aliases(policy: dict) -> dict:
    template = (REPO_ROOT / "roles/llm_router/templates/config.yaml.j2").read_text(encoding="utf-8")
    start = template.index("  model_group_alias:")
    end = template.index("{% if _hermes_default_fallback_chain", start)
    env = jinja2.Environment(trim_blocks=True, autoescape=False)
    env.filters.update(
        {
            "to_json": json.dumps,
            "bool": lambda value: str(value).lower() in {"1", "true", "yes", "on"},
        }
    )
    rendered = env.from_string(template[start:end]).render(
        llm_router_model_group_aliases={},
        llm_router_vikunja_clerk_key_policy={"enabled": False, "default_aliases": {}},
        llm_router_slack_clerk_key_policy=policy,
    )
    return yaml.safe_load(rendered).get("model_group_alias") or {}


def _managed_models() -> list[str]:
    value = ROUTER["_llm_router_slack_clerk_managed_models"]
    if isinstance(value, str):
        value = yaml.safe_load(render(value, dict(ROUTER), lenient=True))
    return value


def _project_caller_keys() -> dict[str, dict]:
    aliases = ["claude-code", "codex", "litellm-local-workstation"]
    policy = dict(_policy(), enabled=True)
    profiles = HERMES["hermes_agent_profiles"]
    keys = [
        {"alias": alias, "trust_caller": alias, "models": [], "aliases": {}}
        for alias in aliases
    ]
    context = {
        **ROUTER,
        "_llm_router_hermes_profile_keys": [],
        "_llm_router_static_virtual_keys": [],
        "_llm_router_target_virtual_keys": keys,
        "_llm_router_workstation_virtual_keys": [],
        "_llm_router_agent_keys": [],
        "_llm_router_hermes_locked_profile_models": [
            "agent-" + profile["name"] for profile in profiles if profile.get("locked")
        ],
        "llm_router_hermes_clerk_caller_key_aliases": aliases,
        "llm_router_vikunja_clerk_key_policy": {"enabled": False},
        "_llm_router_vikunja_clerk_managed_models": [],
        "llm_router_slack_clerk_key_policy": policy,
        "_llm_router_slack_clerk_managed_models": _managed_models(),
        "_llm_router_trusted_caller_tiers": ["trusted", "public"],
        "agent_callers_default_tier": "untrusted",
        "ai_callers": {
            "claude-code": {"trust_tier": "trusted"},
            "codex": {"trust_tier": "untrusted"},
            "litellm-local-workstation": {"trust_tier": "trusted"},
        },
        "llm_router_acceptance_candidates_enabled": False,
    }
    projected = yaml.safe_load(render(ROUTER["_llm_router_declared_virtual_keys"], context))
    return {key["alias"]: key for key in projected}


def test_both_switches_default_off_and_render_no_slack_model_or_alias() -> None:
    assert ROUTER["llm_router_hermes_slack_clerk_key_enabled"] is False
    assert ROUTER["llm_router_hermes_slack_clerk_variants_enabled"] is False

    models = _render_profile_models(False, False)
    assert not any(model in models for model in SLACK_MODELS)
    assert _render_aliases(dict(_policy(), enabled=False)) == {}


def test_variants_render_profile_models_and_untrusted_or_inbox_keys_get_no_slack_model() -> None:
    models = _render_profile_models(False, True)
    assert all(f"model_name: agent-slack-clerk-{name}" in models for name in (
        "workstation", "hermes", "pepper", "openhands", "jobs",
    ))
    assert "model_name: agent-slack-clerk\n" not in models
    assert _render_aliases(dict(_policy(), enabled=True)) == {
        "agent-slack-clerk": "agent-slack-clerk-pepper",
    }

    callers = _project_caller_keys()
    assert set(callers["claude-code"]["models"]) & SLACK_MODELS == {
        "agent-slack-clerk-workstation",
    }
    for alias in ("codex", "litellm-local-workstation"):
        assert not (set(callers[alias]["models"]) & SLACK_MODELS)
        assert "agent-slack-clerk" not in callers[alias].get("aliases", {})


def test_inbox_role_is_an_explicit_empty_grant() -> None:
    assert _policy()["roles"]["inbox"] == {"aliases": {}, "models": []}
