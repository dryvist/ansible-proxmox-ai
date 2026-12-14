"""Hindsight bank isolation and profile contracts for Hermes agents."""

from __future__ import annotations

from jinja2 import Environment, StrictUndefined

from _hindsight_shared import ROLE_ROOT, _render_hindsight_config, _task
from _role_files import role_defaults


def test_agents_share_hindsight_service_but_not_memory_banks() -> None:
    defaults = role_defaults(ROLE_ROOT)
    hermes = _render_hindsight_config("hermes")
    donna = _render_hindsight_config("donna")
    jarvis = _render_hindsight_config("jarvis")

    bank_env = Environment()
    bank_env.filters["bool"] = bool
    bank_id = bank_env.from_string(defaults["hermes_agent_memory_bank_id"])
    for identity in ['hermes', 'hermes-private', 'donna', 'jarvis']:
        assert bank_id.render(hermes_agent_id=identity, hermes_agent_is_isolated=False) == identity
    assert bank_id.render(hermes_agent_id='pepper', hermes_agent_is_isolated=True) == 'pepper'
    assert bank_id.render(hermes_agent_id='tracker-x', hermes_agent_is_isolated=True) == 'tracker-x'
    assert hermes["mode"] == donna["mode"] == jarvis["mode"] == "local_external"
    assert hermes["api_url"] == donna["api_url"] == jarvis["api_url"]
    assert hermes["api_key"] == donna["api_key"] == jarvis["api_key"] == "fixture-hindsight-api-key"
    assert hermes["bank_id"] == "hermes"
    assert donna["bank_id"] == "donna"
    assert jarvis["bank_id"] == "jarvis"
    assert len({hermes["bank_id"], donna["bank_id"], jarvis["bank_id"]}) == 3


def test_gateway_config_uses_the_identity_key_and_tier_bank() -> None:
    config = _render_hindsight_config(
        "hermes-private",
        gateway_key="fixture-hermes-private-gateway-key",
        profile_bank_id="hermes-private-splunk",
    )

    assert config["api_url"] == "https://mcp.example.test/hindsight"
    assert config["api_key"] == "fixture-hermes-private-gateway-key"
    assert config["bank_id"] == "hermes-private-trusted"


def test_a_profile_bank_overrides_the_agent_bank_only_when_set() -> None:
    assert _render_hindsight_config("hermes")["bank_id"] == "hermes"
    assert _render_hindsight_config("hermes", profile_bank_id="hermes-splunk")["bank_id"] == "hermes-splunk"


def test_locked_profile_uses_its_own_bank_with_context_auto_retain() -> None:
    common = _render_hindsight_config("hermes")
    config = _render_hindsight_config(
        "hermes", profile_bank_id="hermes-vikunja-clerk", locked=True
    )
    locked_values = {
        "auto_retain": True,
        "auto_recall": True,
        "memory_mode": "context",
        "recall_max_tokens": 1024,
        "recall_indicator": False,
        "retain_indicator": False,
    }

    assert config["bank_id"] == "hermes-vikunja-clerk"
    assert {key: config[key] for key in locked_values} == locked_values
    assert set(config) - set(common) == set(locked_values)

    deployment = _task("Deploy the hindsight provider config for profile {{ item.name }}")
    expected_when = "not (item.locked | default(false) | bool) or item.memory_bank_id is defined"
    assert deployment["vars"]["hermes_agent_profile_locked"] == (
        "{{ item.locked | default(false) | bool }}"
    )
    assert expected_when in deployment["when"]
    assert "hermes_agent_memory_provider == 'hindsight'" in deployment["when"]
    assert "item.memory_enabled | default(true) | bool" in deployment["when"]


def test_a_gateway_key_refuses_a_profile_bank_instead_of_sharing_the_gateway_bank() -> None:
    check = _task("Refuse a profile memory bank that the agentgateway key would override")["ansible.builtin.assert"]["that"][0]
    env = Environment(undefined=StrictUndefined)

    def passes(item: dict, gateway_key: str) -> bool:
        return env.from_string("{{ " + check + " }}").render(
            item=item, hermes_agent_memory_gateway_key=gateway_key
        ) == "True"

    assert passes({"name": "homelab-admin", "memory_bank_id": "donna-homelab-admin"}, "")
    assert passes({"name": "assistant-pulse"}, "fixture-donna-gateway-key")
    assert not passes({"name": "homelab-admin", "memory_bank_id": "donna-homelab-admin"}, "fixture-donna-gateway-key")
