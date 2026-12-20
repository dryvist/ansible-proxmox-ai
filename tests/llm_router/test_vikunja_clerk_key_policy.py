"""Caller policy for the per-role tracker clerk variants."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import jinja2
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tests" / "hermes_agent"))
from _shell_harness_shared import defaults_of, render  # noqa: E402

ROUTER = defaults_of("llm_router")
CALLING_ROLES = ["workstation", "hermes", "pepper", "openhands", "untrusted", "jobs", "inbox"]
AGENTS = ["clerk", "triage", "nightly", "windows"]


def _policy(semaphore_agent: bool = True) -> dict:
    value = ROUTER["llm_router_vikunja_clerk_key_policy"]
    if isinstance(value, str):
        context = {**ROUTER, "llm_router_hermes_semaphore_converge_key_enabled": semaphore_agent}
        value = yaml.safe_load(render(value, context, lenient=True))
    return value


def test_switch_off_by_default_and_default_alias_is_inbox() -> None:
    policy = _policy()
    assert policy["enabled"] is False
    assert policy["default_aliases"] == {"agent-vikunja-clerk": "agent-vikunja-clerk-inbox"}


def test_outside_trusted_keys_get_only_the_untrusted_variant() -> None:
    entry = _policy()["outside_trusted"]
    assert entry["aliases"] == {"agent-vikunja-clerk": "agent-vikunja-clerk-untrusted"}
    assert entry["models"] == ["agent-vikunja-clerk-untrusted"]


def test_each_role_reaches_only_its_own_clerk_variant() -> None:
    policy = _policy()
    variants = {f"agent-vikunja-clerk-{role}" for role in CALLING_ROLES}
    for role in CALLING_ROLES:
        entry = policy["roles"][role]
        target = f"agent-vikunja-clerk-{role}"
        assert entry["aliases"] == {"agent-vikunja-clerk": target}
        assert set(entry["models"]) & variants == {target}
    for role in ("pepper", "openhands", "untrusted", "inbox"):
        assert policy["roles"][role]["models"] == [f"agent-vikunja-clerk-{role}"]


def test_workstation_semaphore_role_derives_all_workstation_grants_and_adds_semaphore() -> None:
    roles = _policy()["roles"]
    workstation = roles["workstation"]
    semaphore = roles["workstation-semaphore-converge"]

    assert semaphore["aliases"] == workstation["aliases"]
    assert set(semaphore["models"]) == set(workstation["models"]) | {"agent-semaphore-converge"}


def test_semaphore_role_omits_the_agent_while_its_key_is_switched_off() -> None:
    roles = _policy(semaphore_agent=False)["roles"]

    assert set(roles["workstation-semaphore-converge"]["models"]) == set(roles["workstation"]["models"])


def test_youtrack_clerk_is_granted_to_workstation_and_donna_only() -> None:
    roles = _policy()["roles"]
    assert "agent-youtrack-clerk" in roles["workstation"]["models"]
    assert roles["donna"] == {"aliases": {}, "models": ["agent-youtrack-clerk"]}
    assert all("agent-youtrack-clerk" not in roles[r]["models"] for r in CALLING_ROLES if r != "workstation")


def test_schedules_belong_to_hermes() -> None:
    roles = _policy()["roles"]
    assert {"agent-vikunja-triage", "agent-vikunja-nightly", "agent-vikunja-windows"} <= set(roles["hermes"]["models"])
    assert "agent-vikunja-triage" not in roles["workstation"]["models"]
    assert "agent-vikunja-windows" in roles["workstation"]["models"]
    assert "agent-vikunja-windows" in roles["jobs"]["models"]


def test_key_roles_fail_closed_for_the_shared_proxy_and_exclude_ci() -> None:
    policy = _policy()
    key_roles = policy["key_roles"]
    assert key_roles["litellm-local-workstation"] == "inbox"
    assert key_roles["hermes-default"] == "hermes"
    assert key_roles["claude-code"] == "workstation-semaphore-converge"
    assert key_roles["codex"] == "workstation"
    assert key_roles["openhands"] == "openhands"
    assert key_roles["donna"] == "donna"
    assert set(key_roles.values()) <= set(CALLING_ROLES) | {
        "vikunja-pm", "workstation-semaphore-converge", "donna"
    }
    excluded = set(policy["excluded_key_aliases"])
    assert {"github-actions", "github-actions-ci-fix", "github-actions-pr-review",
            "github-actions-oss"} <= excluded
    assert excluded.isdisjoint(key_roles)
    assert "evals" not in key_roles


def test_vikunja_pm_key_gets_only_the_three_tracker_models_and_no_clerk_alias() -> None:
    policy = _policy()
    assert policy["key_roles"]["hermes-vikunja-pm"] == "vikunja-pm"
    assert policy["roles"]["vikunja-pm"] == {
        "aliases": {},
        "models": ["agent-vikunja-triage", "agent-vikunja-nightly", "agent-vikunja-windows"],
    }


def test_evaluation_key_reaches_only_acceptance_variants() -> None:
    acceptance = _policy()["acceptance"]
    assert acceptance["key_alias"] == "evals"
    assert acceptance["aliases"] == {
        f"agent-vikunja-{agent}": f"agent-vikunja-{agent}-acceptance" for agent in AGENTS
    }
    assert set(acceptance["models"]) == set(acceptance["aliases"].values())


def test_key_scopes_consume_the_policy_and_template_honours_the_gate() -> None:
    scopes = (REPO_ROOT / "roles/llm_router/defaults/main/59c-declared-virtual-keys.yml").read_text(encoding="utf-8")
    assert "llm_router_vikunja_clerk_key_policy" in scopes
    assert "excluded_key_aliases" in scopes
    template = (REPO_ROOT / "roles/llm_router/templates/model-list-hermes-agents.yaml.j2").read_text(encoding="utf-8")
    assert "feature_gate" in template


def test_enabled_scope_projection_applies_trust_before_key_roles() -> None:
    policy = _policy()
    policy["enabled"] = True
    locked_models = [
        model
        for entry in policy["roles"].values()
        for model in entry["models"]
    ] + policy["acceptance"]["models"] + list(policy["acceptance"]["aliases"])
    keys = [
        {"alias": "claude-code", "trust_caller": "fixture-workstation", "models": []},
        {"alias": "codex", "trust_caller": "fixture-outside", "models": []},
        {"alias": "agy", "trust_caller": "fixture-inbox", "models": []},
    ]
    context = {
        **ROUTER,
        "_llm_router_hermes_profile_keys": [],
        "_llm_router_static_virtual_keys": keys,
        "_llm_router_target_virtual_keys": [],
        "_llm_router_workstation_virtual_keys": [],
        "_llm_router_agent_keys": [],
        "_llm_router_hermes_locked_profile_models": locked_models,
        "llm_router_hermes_clerk_caller_key_aliases": ["claude-code", "codex", "agy"],
        "llm_router_vikunja_clerk_key_policy": policy,
        # The real role resolves this lazily; this one-pass render needs its value.
        "_llm_router_vikunja_clerk_managed_models": yaml.safe_load(
            render(ROUTER["_llm_router_vikunja_clerk_managed_models"], dict(ROUTER), lenient=True)
        ),
        "_llm_router_trusted_caller_tiers": ["trusted"],
        "agent_callers_default_tier": "untrusted",
        "ai_callers": {
            "fixture-workstation": {"trust_tier": "trusted"},
            "fixture-outside": {"trust_tier": "public"},
            "fixture-inbox": {"trust_tier": "trusted"},
        },
    }
    projected = yaml.safe_load(render(ROUTER["_llm_router_declared_virtual_keys"], context))
    by_alias = {key["alias"]: key for key in projected}

    assert set(by_alias["claude-code"]["models"]) == set(
        policy["roles"]["workstation-semaphore-converge"]["models"]
    )
    assert "agent-semaphore-converge" in by_alias["claude-code"]["models"]
    assert by_alias["claude-code"]["aliases"] == policy["roles"]["workstation-semaphore-converge"]["aliases"]
    assert by_alias["codex"]["models"] == policy["outside_trusted"]["models"]
    assert "agent-semaphore-converge" not in by_alias["codex"]["models"]
    assert by_alias["codex"]["aliases"] == policy["outside_trusted"]["aliases"]
    assert by_alias["agy"]["models"] == policy["roles"]["inbox"]["models"]
    assert "agent-semaphore-converge" not in by_alias["agy"]["models"]
    assert by_alias["agy"]["aliases"] == {}


def test_disabled_variants_exclude_managed_semaphore_model_from_generic_caller_keys() -> None:
    policy = dict(_policy(), enabled=False)
    keys = [
        {"alias": alias, "trust_caller": alias, "models": []}
        for alias in ("claude-code", "codex", "agy")
    ]
    context = {
        **ROUTER,
        "_llm_router_hermes_profile_keys": [],
        "_llm_router_static_virtual_keys": keys,
        "_llm_router_target_virtual_keys": [],
        "_llm_router_workstation_virtual_keys": [],
        "_llm_router_agent_keys": [],
        "_llm_router_hermes_locked_profile_models": ["agent-semaphore-converge"],
        "llm_router_hermes_clerk_caller_key_aliases": ["claude-code", "codex", "agy"],
        "llm_router_vikunja_clerk_key_policy": policy,
        "_llm_router_vikunja_clerk_managed_models": yaml.safe_load(
            render(ROUTER["_llm_router_vikunja_clerk_managed_models"], dict(ROUTER), lenient=True)
        ),
        "_llm_router_trusted_caller_tiers": ["trusted"],
        "agent_callers_default_tier": "untrusted",
        "ai_callers": {
            alias: {"trust_tier": "trusted"} for alias in ("claude-code", "codex", "agy")
        },
    }

    projected = yaml.safe_load(render(ROUTER["_llm_router_declared_virtual_keys"], context))

    assert all("agent-semaphore-converge" not in key["models"] for key in projected)


def _clerk_keys_by_alias(ai_callers: dict) -> dict:
    policy = dict(_policy(), enabled=True)
    keys = [{"alias": a, "trust_caller": a, "models": []}
            for a in ("litellm-local-workstation", "pepper", "openhands", "zcode", "claude-code")]
    context = {
        **ROUTER,
        "_llm_router_hermes_profile_keys": [],
        "_llm_router_static_virtual_keys": [],
        "_llm_router_target_virtual_keys": keys,
        "_llm_router_workstation_virtual_keys": [],
        "_llm_router_agent_keys": [],
        "_llm_router_hermes_locked_profile_models": [],
        "llm_router_hermes_clerk_caller_key_aliases": [key["alias"] for key in keys],
        "llm_router_vikunja_clerk_key_policy": policy,
        "_llm_router_vikunja_clerk_managed_models": [],
        # As the live registry declares: every non-default tier is lifted.
        "_llm_router_trusted_caller_tiers": ["trusted", "public"],
        "agent_callers_default_tier": "untrusted",
        "ai_callers": ai_callers,
    }
    projected = yaml.safe_load(render(ROUTER["_llm_router_declared_virtual_keys"], context))
    return {key["alias"]: key for key in projected}


def _clerk_alias_by_key(ai_callers: dict) -> dict:
    return {
        alias: key["aliases"].get("agent-vikunja-clerk")
        for alias, key in _clerk_keys_by_alias(ai_callers).items()
    }


def test_public_tier_keeps_only_an_inbox_role_and_trust_decides_the_rest() -> None:
    assert _policy()["public_roles"] == ["inbox"]
    assert _clerk_alias_by_key({
        "litellm-local-workstation": {"trust_tier": "public"},
        "pepper": {"trust_tier": "trusted"},
        "zcode": {"trust_tier": "untrusted"},
        "claude-code": {"trust_tier": "trusted"},
    }) == {
        "litellm-local-workstation": "agent-vikunja-clerk-inbox",
        "pepper": "agent-vikunja-clerk-pepper",
        "openhands": "agent-vikunja-clerk-openhands",
        "zcode": "agent-vikunja-clerk-untrusted",
        "claude-code": "agent-vikunja-clerk-workstation",
    }
    # A public-tier key mapped to a broader role, or a caller missing from the registry, gets the untrusted grant.
    assert _clerk_alias_by_key({"claude-code": {"trust_tier": "public"}})["claude-code"] == "agent-vikunja-clerk-untrusted"
    assert _clerk_alias_by_key({"openhands": {"trust_tier": "public"}})["openhands"] == "agent-vikunja-clerk-untrusted"
    assert _clerk_alias_by_key({})["pepper"] == "agent-vikunja-clerk-untrusted"


def test_openhands_gets_its_narrow_role_and_zcode_stays_outside_trusted() -> None:
    policy = _policy()
    keys = _clerk_keys_by_alias({
        "openhands": {"trust_tier": "untrusted"},
        "zcode": {"trust_tier": "untrusted"},
    })
    assert policy["untrusted_roles"] == ["openhands"]
    assert keys["openhands"]["aliases"] == {
        "agent-vikunja-clerk": "agent-vikunja-clerk-openhands"
    }
    assert keys["openhands"]["models"] == ["agent-vikunja-clerk-openhands"]
    assert keys["zcode"]["aliases"] == policy["outside_trusted"]["aliases"]
    assert keys["zcode"]["models"] == policy["outside_trusted"]["models"]

    tiers = ROUTER["llm_router_vikunja_clerk_app_tiers"]
    if isinstance(tiers, str):
        tiers = yaml.safe_load(render(tiers, dict(ROUTER)))
    openhands = next(row for row in tiers if row["id"] == "vikunja-openhands")
    assert openhands["allowed_tools"] == ["tasks_read", "task_comments_create"]


def test_default_alias_renders_outside_the_registry_alias_map() -> None:
    """Registry asserts accept only served models, and the public clerk name targets an agent profile model."""
    role = REPO_ROOT / "roles" / "llm_router"
    assert "vikunja_clerk_key_policy" not in (role / "defaults/main/50-direct-routes.yml").read_text()
    template = (role / "templates/config.yaml.j2").read_text()
    block = template[template.index("  model_group_alias:") : template.index("{% if _hermes_default_fallback_chain")]
    env = jinja2.Environment(trim_blocks=True, autoescape=False)
    env.filters.update(to_json=json.dumps, bool=bool)
    for enabled, extra in ((True, _policy()["default_aliases"]), (False, {})):
        rendered = env.from_string(block).render(
            llm_router_model_group_aliases={"default": "medium"},
            llm_router_vikunja_clerk_key_policy=dict(_policy(), enabled=enabled),
        )
        assert yaml.safe_load(rendered)["model_group_alias"] == {"default": "medium", **extra}
