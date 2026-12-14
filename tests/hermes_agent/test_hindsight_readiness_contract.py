"""Guard managed Hindsight dependencies and per-agent banks.

Hermes's uv venv lacks pip/ensurepip, so the role owns client installation.
Agents share a service but have separate banks; profiles share theirs unless
they set memory_bank_id.
"""

from __future__ import annotations

from pathlib import Path

import jinja2
from jinja2 import Environment
import yaml

from _hindsight_shared import (
    ROLE_ROOT,
    _render_hindsight_config,
    _render_hindsight_config_text,
    _verify_task,
)
from _role_files import role_defaults


def test_hindsight_client_is_managed_in_the_hermes_uv_venv() -> None:
    hindsight = next(
        plugin for plugin in role_defaults(ROLE_ROOT)["hermes_agent_plugins_core"] if plugin["name"] == "hindsight"
    )
    assert "'hindsight-client' ~ hermes_agent_hindsight_client_pin" in str(hindsight["requirements"])

    assert_tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "assert_plugins.yml").read_text())
    read_version = next(t for t in assert_tasks if t.get("name") == "Read the installed Hindsight client version from the Hermes venv")
    assert_pin = next(t for t in assert_tasks if t.get("name") == "Assert the Hermes venv has the pinned Hindsight client")
    assert read_version["ansible.builtin.command"]["argv"][0] == "{{ hermes_agent_venv_python }}"
    assert "version('hindsight-client')" in read_version["ansible.builtin.command"]["argv"][2]
    assert "hermes_agent_hindsight_client_version" in str(assert_pin)


def test_selected_hindsight_client_is_verified_with_provider_activation_gated() -> None:
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "assert_plugins.yml").read_text())
    read_version = next(t for t in tasks if t.get("register") == "hermes_agent_hindsight_client_version_installed")
    assert_pin = next(t for t in tasks if t.get("name") == "Assert the Hermes venv has the pinned Hindsight client")
    env = Environment()
    for plugins in ([{"name": "hindsight"}], [], [{"name": "dryvist-guardrails"}]):
        for provider in ("", "hindsight"):
            for check_mode in (False, True):
                context = dict(hermes_agent_plugins_selected=plugins,
                               hermes_agent_memory_provider=provider,
                               ansible_check_mode=check_mode)
                for task in (read_version, assert_pin):
                    conditions = task["when"]
                    if isinstance(conditions, str):
                        conditions = [conditions]
                    selected = any(plugin["name"] == "hindsight" for plugin in plugins)
                    expected = selected and (task is read_version or not check_mode)
                    assert all(env.compile_expression(condition)(**context)
                               for condition in conditions) is expected


def test_hindsight_is_the_default_provider_and_local_memory_stays_off() -> None:
    defaults = role_defaults(ROLE_ROOT)
    provider_template = Environment().from_string(
        str(defaults["hermes_agent_memory_provider"])
    )
    provider_template.environment.filters["bool"] = lambda value: str(value).lower() in {"true", "1", "yes", "on"}
    assert provider_template.render().strip() == "hindsight"
    assert provider_template.render(hindsight_service_enabled=False).strip() == "hindsight"
    assert provider_template.render(hindsight_service_enabled=True).strip() == "hindsight"

    for template_name in ("config.yaml.j2", "config-profile.yaml.j2"):
        source = (ROLE_ROOT / "templates" / template_name).read_text()
        memory = source.split("memory:\n", 1)[1].split("\nlogging:", 1)[0]
        if template_name == "config.yaml.j2":
            assert "provider: {{ hermes_agent_memory_provider }}" in memory
            assert "memory_enabled: false" in memory
            assert "user_profile_enabled: false" in memory
        else:
            # Built-in memory stays off. A profile uses Hindsight only when its
            # memory switch is on and it has its own memory_bank_id.
            assert "{% set _external_memory_on = hermes_agent_profile.memory_enabled | default(true) | bool and _profile_memory_bank_id | length > 0 and hermes_agent_memory_provider == 'hindsight' %}" in source
            assert "{% set _profile_memory_bank_id = hermes_agent_profile.memory_bank_id | default('') | trim %}" in source
            assert "provider: {{ hermes_agent_memory_provider if _external_memory_on else 'builtin' }}" in memory
            assert "memory_enabled: false" in memory
            assert "user_profile_enabled: false" in memory


def test_builtin_provider_skips_every_hindsight_http_and_readiness_task() -> None:
    config_tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "config_and_content.yml").read_text())
    splunk_config = next(
        task
        for task in config_tasks
        if task.get("name") == "Manage Splunk memory bank extraction mode"
    )
    assert "hermes_agent_memory_provider == 'hindsight'" in splunk_config["when"]

    config_task_names = (
        "Ensure the hindsight config dir exists",
        "Deploy the hindsight provider config (mode + embedded-daemon LLM)",
    )
    for task_name in config_task_names:
        task = next(task for task in config_tasks if task.get("name") == task_name)
        assert task["when"] == "hermes_agent_memory_provider == 'hindsight'"

    verify = yaml.safe_load((ROLE_ROOT / "tasks" / "verify.yml").read_text())[0]["block"]
    recall = next(
        task
        for task in verify
        if task.get("name") == "Gate — Hindsight performs a read-only recall from this agent bank"
    )
    assert recall["when"] == "hermes_agent_memory_provider == 'hindsight'"


def test_provider_change_restarts_full_gateway_process() -> None:
    finalize = yaml.safe_load((ROLE_ROOT / "tasks" / "finalize.yml").read_text())
    stats = next(task for task in finalize if task.get("name") == "Stat the gateway input files")
    assert "config.yaml" in str(stats)
    restart = next(
        task
        for task in finalize
        if task.get("name") == "Restart a gateway whose inputs differ from the recorded digest"
    )
    assert restart["notify"] == "Restart hermes-gateway"
    handler = yaml.safe_load((ROLE_ROOT / "handlers" / "main.yml").read_text())
    gateway_restart = next(task for task in handler if task.get("name") == "Restart hermes-gateway")
    assert gateway_restart["ansible.builtin.command"] == "{{ hermes_agent_cron_drain_restart_script }}"


def test_hindsight_readiness_probe_is_read_only_and_uses_rendered_agent_config() -> None:
    probe = _verify_task("Gate — Hindsight performs a read-only recall from this agent bank")
    argv = probe["ansible.builtin.command"]["argv"]
    defaults = role_defaults(ROLE_ROOT)
    assert argv[:2] == ["timeout", "{{ hermes_agent_verify_hindsight_timeout }}"]
    assert defaults["hermes_agent_verify_hindsight_timeout"] == "60s"
    assert argv[2] == "{{ hermes_agent_venv_python }}"
    assert argv[3] == "-c"
    assert probe["retries"] == "{{ hermes_agent_verify_probe_retries }}"
    assert probe["delay"] == "{{ hermes_agent_verify_probe_delay }}"
    assert probe["until"] == "hermes_agent_hindsight_recall_probe.rc == 0"
    assert probe["check_mode"] is False
    assert probe["when"] == "hermes_agent_memory_provider == 'hindsight'"

    source = argv[4]

    assert "from hindsight_client import Hindsight" in source
    assert "hindsight/config.json" in source
    assert "client.arecall(" in source
    assert 'api_key=config["api_key"]' in source
    assert "bank_id=config[\"bank_id\"]" in source
    assert 'tags=["ansible-readiness-probe"]' in source
    assert 'tags_match="any_strict"' in source
    assert "retain" not in source.lower()



def test_an_unseeded_gateway_key_keeps_the_direct_config_values() -> None:
    config = _render_hindsight_config("hermes")

    assert config["api_url"] == "https://hindsight.example.test"
    assert config["api_key"] == "fixture-hindsight-api-key"
    assert config["bank_id"] == "hermes"



def test_gateway_config_never_uses_the_hindsight_tenant_key() -> None:
    config = _render_hindsight_config(
        "hermes", gateway_key="fixture-hermes-gateway-key"
    )

    assert config["api_key"] == "fixture-hermes-gateway-key"
    assert config["api_key"] != "fixture-hindsight-api-key"



def test_nonlocked_local_external_config_matches_develop_render_byte_for_byte() -> None:
    expected = (
        Path(__file__).parent / "fixtures" / "hindsight-config-nonlocked-develop.json"
    ).read_text()
    assert _render_hindsight_config_text("hermes") == expected




def test_hindsight_config_enables_current_turn_recall_in_both_modes() -> None:
    assert _render_hindsight_config("hermes", mode="local_external")["recall_sync"] is True
    assert _render_hindsight_config("hermes", mode="local_embedded")["recall_sync"] is True


def test_local_external_hindsight_config_requires_api_key() -> None:
    try:
        _render_hindsight_config("hermes", include_api_key=False)
    except (jinja2.UndefinedError, ValueError):
        return
    raise AssertionError("Hermes Hindsight config rendered without an API key")
