"""The container -> agent map skips roster agents that publish no container."""

from __future__ import annotations

import pytest

from _eval_support import GROUP_VARS, ROOT, load_yaml, render

ROSTER = {
    "hermes": {"container": "hermes-agent", "owns": [], "trust_tier": "trusted"},
    "router-only": {"owns": [], "trust_tier": "untrusted", "specializations": []},
    "donna": {"container": "hermes-donna", "owns": [], "trust_tier": "trusted"},
    "jarvis": {"container": "hermes-jarvis", "owns": [], "trust_tier": "trusted"},
}
EXPECTED = {"hermes-agent": "hermes", "hermes-donna": "donna", "hermes-jarvis": "jarvis"}


def _inventory_expression() -> str:
    (task,) = load_yaml(ROOT / "inventory/load_tofu/derive_agent_map.yml")
    return task["ansible.builtin.set_fact"]["_ai_agent_by_container"]


@pytest.mark.parametrize(
    ("expression", "variables"),
    [
        pytest.param(
            load_yaml(GROUP_VARS / "all/01-agent-roster.yml")["ai_agent_by_container"],
            {"ai_agents": ROSTER},
            id="group-vars",
        ),
        pytest.param(_inventory_expression(), {"_ai_agents": ROSTER}, id="inventory-loader"),
    ],
)
def test_agent_without_container_is_skipped(expression: str, variables: dict) -> None:
    assert render(expression, variables) == EXPECTED
