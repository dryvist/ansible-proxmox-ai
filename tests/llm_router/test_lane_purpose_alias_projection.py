"""Purpose aliases inherit the matching lane fallback, key scope, and probe access."""

from __future__ import annotations

import yaml
from jinja2 import Environment, StrictUndefined

from test_alias_sources import REPO_ROOT, _Permissive
from test_lane_fallback_chains import load_registry


ROUTER_DEFAULTS = REPO_ROOT / "roles/llm_router/defaults/main"
KEY_DEFAULTS = (
    "56-virtual-keys.yml",
    "56-static-virtual-keys.yml",
)


def _environment() -> Environment:
    env = Environment(undefined=StrictUndefined)
    env.filters["bool"] = bool
    env.filters["dict2items"] = lambda value: [
        {"key": key, "value": item} for key, item in value.items()
    ]
    return env


def _render_default(file_name: str, variable: str, **context):
    defaults = yaml.load(
        (ROUTER_DEFAULTS / file_name).read_text(encoding="utf-8"),
        Loader=_Permissive,
    ) or {}
    rendered = _environment().from_string(defaults[variable]).render(**context)
    return yaml.safe_load(rendered)


def _render_expression(expression: str, context: dict) -> list[str]:
    rendered = _environment().from_string(expression).render(**context)
    return yaml.safe_load(rendered)


def _walk_dicts(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from _walk_dicts(child)
    elif isinstance(value, list):
        for child in value:
            yield from _walk_dicts(child)


def _ci_key_scope_expression(file_name: str) -> str:
    defaults = yaml.load(
        (ROUTER_DEFAULTS / file_name).read_text(encoding="utf-8"),
        Loader=_Permissive,
    ) or {}
    if file_name == "56-virtual-keys.yml":
        # This file supplies the CI alias component that the static
        # github-actions key includes in its models expression.
        expression = defaults.get("llm_router_ci_local_model_aliases")
        assert expression is not None, (
            f"{file_name}: missing github-actions alias scope projection"
        )
        return expression

    static_keys = defaults.get("_llm_router_static_virtual_keys_core", [])
    key = next(
        (
            row
            for row in _walk_dicts(static_keys)
            if row.get("router_settings_ref") == "private" and "models" in row
        ),
        None,
    )
    assert key is not None, (
        f"{file_name}: missing github-actions private key model scope"
    )
    return key["models"]


def test_lane_purpose_aliases_match_their_registry_twins_everywhere():
    registry = load_registry()
    pairs = [
        (entry, lane, alias)
        for entry in registry
        for lane, aliases in (entry.get("lane_purpose_aliases") or {}).items()
        for alias in aliases
    ]
    assert pairs, "registry declares no lane purpose alias pairs"
    assert all(
        alias in (entry.get("stable_aliases") or [])
        for entry, _, alias in pairs
    )

    declared_lanes = {
        lane
        for entry in registry
        for lane in (entry.get("lane_purpose_aliases") or {})
    }
    assert len(declared_lanes) >= 2
    lane_fallbacks = {
        lane: [f"fixture-{lane}-fallback"] for lane in declared_lanes
    }
    purpose_aliases = _render_default(
        "58-review-key-fallbacks.yml",
        "llm_router_lane_purpose_aliases",
        llm_router_model_registry=registry,
    )
    assert set(purpose_aliases) == declared_lanes
    assert all(
        aliases == list(dict.fromkeys(aliases))
        for aliases in purpose_aliases.values()
    )
    assert all(
        alias in purpose_aliases[lane]
        for _, lane, alias in pairs
    )

    primary = next(
        (entry for entry in registry if entry.get("serving_role") == "primary"),
        None,
    )
    assert primary is not None, "registry has no entry with serving_role='primary'"
    aliases = primary["stable_aliases"]
    route_group = primary["route_group"]
    model_aliases = {
        alias: entry.get("route_group", entry["client_model_id"])
        for entry in registry
        for alias in entry.get("stable_aliases", [])
    }
    review_aliases = {}
    for scope in ("local", "oss", "private"):
        alias = next(
            (
                alias
                for alias in aliases
                if alias.startswith("review-") and alias.endswith(scope)
            ),
            None,
        )
        assert alias is not None, (
            f"primary registry stable_aliases has no review alias for {scope} scope"
        )
        review_aliases[scope] = alias

    context = {
        "llm_router_model_registry": registry,
        "llm_router_model_group_aliases": model_aliases,
        "llm_router_entry_point_names": aliases + [route_group],
        "llm_router_review_aliases": review_aliases,
        "llm_router_review_local_chain": [],
        "llm_router_review_oss_chain": [],
        "llm_router_review_private_chain": [],
        "llm_router_lane_purpose_aliases": purpose_aliases,
        "llm_router_subagent_public_enabled": False,
        "llm_router_vllm_models": [],
        "_llm_router_m_hermes_cloud_models_credentialed": [],
        "llm_router_benchmark_only_model_names": [],
        "llm_router_sandbox_only_model_ids": [],
        "llm_router_primary_model": route_group,
        "llm_router_small_model": "fixture-small",
        "llm_router_large_model": "fixture-large",
        "llm_router_direct_route_aliases": [],
        "llm_router_agent_only_groups": [],
        "llm_router_studio_model_names": [],
    }
    context.update(
        {
            f"llm_router_{lane}_fallback_chain": chain
            for lane, chain in lane_fallbacks.items()
        }
    )

    overrides = _render_default(
        "58-review-key-fallbacks.yml",
        "llm_router_entry_point_fallback_overrides",
        **context,
    )
    lane_names = _render_default(
        "58-review-key-fallbacks.yml", "llm_router_lane_names", **context
    )
    context["llm_router_entry_point_fallback_overrides"] = overrides
    context["llm_router_lane_names"] = lane_names
    context["llm_router_ci_local_model_aliases"] = _render_default(
        "56-virtual-keys.yml", "llm_router_ci_local_model_aliases", **context
    )
    key_scopes = {
        file_name: _render_expression(_ci_key_scope_expression(file_name), context)
        for file_name in KEY_DEFAULTS
    }

    for _, lane, alias in pairs:
        assert overrides[alias] == overrides[lane] == lane_fallbacks[lane]
        assert alias in lane_names
        for models in key_scopes.values():
            assert (alias in models) == (lane in models)
