"""Locked-profile models and the eval shadows that test_locked_profile_contract.py leaves out."""
from __future__ import annotations

import pytest

from test_eval_profile_contract import _render_config
from test_locked_profile_contract import _clerk, _locked

SHADOW_KEYS = {
    "name", "description", "thinking", "model", "mcp", "locked", "feature_gate",
    "soul_standalone_file", "memory_enabled", "a2a",
}
from test_profile_contract import _RENDER_CONTEXT, ROLE_ROOT, _defaults, _group_vars_all, _jinja_env

# config-profile.yaml.j2 model line before locked profiles honored a declared model.
PRE_SHADOW_MODEL_LINE = (
    "{% set hermes_agent_model = hermes_agent_locked_profile_model if _profile_locked "
    "else hermes_agent_profile.model | default(hermes_agent_model) %}"
)


def _render_text(profile: dict, template: str) -> str:
    defaults = _defaults()
    context = dict(_RENDER_CONTEXT)
    context.update(
        hermes_agent_memory_provider="hindsight",
        hermes_agent_locked_profile_model="local-review-fixture",
        hermes_agent_disabled_toolsets=defaults["hermes_agent_disabled_toolsets"],
        hermes_agent_cron_toolsets=defaults["hermes_agent_api_server_toolsets"],
        hermes_agent_context_limits={},
        hermes_agent_auxiliary_tasks=defaults["hermes_agent_auxiliary_tasks"],
    )
    return _jinja_env().from_string(template).render(hermes_agent_profile=profile, **context)


@pytest.mark.parametrize(
    "profile", [p for p in _locked() if "model" not in p], ids=lambda p: p["name"]
)
def test_locked_profiles_without_a_model_render_as_before(profile: dict) -> None:
    current = (ROLE_ROOT / "templates" / "config-profile.yaml.j2").read_text()
    new_line = (
        "{% set hermes_agent_model = (hermes_agent_profile.model | default(hermes_agent_locked_profile_model)) "
        "if _profile_locked else hermes_agent_profile.model | default(hermes_agent_model) %}"
    )
    assert new_line in current
    before = current.replace(new_line, PRE_SHADOW_MODEL_LINE)
    assert _render_text(profile, current) == _render_text(profile, before)


def test_eval_shadow_renders_its_declared_model_and_only_the_eval_tier() -> None:
    shadow = _shadows()[0]
    config = _render_config(shadow, "hindsight")
    assert config["model"]["default"] == "medium"
    assert set(config["mcp_servers"]) == {"youtrack_eval_write"}
    assert "plugins" not in shadow and "toolsets" not in shadow
    assert shadow["soul_standalone_file"] == _clerk()["soul_standalone_file"]
    assert _group_vars_all()[shadow["feature_gate"]] is False


def _shadows() -> list[dict]:
    return [p for p in _defaults()["hermes_agent_profiles"] if p.get("locked") and "-eval-" in p["name"]]


def test_eval_shadows_are_minimal_gated_and_off() -> None:
    assert [p["name"] for p in _shadows()] == ["youtrack-clerk-eval-medium"]
    for shadow in _shadows():
        assert set(shadow) == SHADOW_KEYS
        assert shadow["mcp"] == ["youtrack_eval_write"]
        assert shadow["thinking"] is False and shadow["memory_enabled"] is False
        assert shadow["feature_gate"] == f"llm_router_hermes_{shadow['name'].replace('-', '_')}_key_enabled"
        assert _group_vars_all()[shadow["feature_gate"]] is False
