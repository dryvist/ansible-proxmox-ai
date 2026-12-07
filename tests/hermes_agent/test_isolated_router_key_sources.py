"""Converge evidence for isolated Hermes router-key source selection."""

import yaml
from ansible.plugins.filter.core import type_debug
from jinja2 import StrictUndefined
from jinja2.nativetypes import NativeEnvironment

from _pepper_identity_shared import ROLE, _secret_path_filter, resolve
from _role_files import resolve_isolated


BOOLEAN_FIELDS = {
    "env_set",
    "legacy_field_present",
    "grammar_field_present",
    "rendered_matches_env",
    "rendered_matches_legacy",
    "rendered_matches_grammar",
    "rendered_has_edge_whitespace",
    "legacy_has_edge_whitespace",
    "grammar_has_edge_whitespace",
    "rendered_type_is_string",
    "rendered_matches_master",
    "rendered_len_eq_legacy_len",
    "rendered_len_eq_grammar_len",
    "rendered_matches_legacy_as_string",
    "rendered_matches_grammar_as_string",
    "rendered_len_gt_0",
    "identity_in_domain_map",
    "identity_in_ai_agents",
    "in_managed_secrets_group",
    "agent_runtime_selected",
}
TYPE_FIELDS = {"rendered_type", "legacy_type", "grammar_type"}
EXPECTED_FIELDS = BOOLEAN_FIELDS | TYPE_FIELDS | {"bao_map_len"}


def _context(**overrides):
    context = {
        "hermes_agent_id": "tracker-x",
        "hermes_agent_identity": "tracker-x",
        "hermes_agent_isolated": True,
        "hermes_agent_env_prefix": "TRACKER_X",
        "hermes_agent_bao": {},
        "environment": {},
        "openbao_secrets_by_domain": {},
        "ai_agents": {},
        "group_names": [],
        "openbao_secrets_agent_runtime_selected": False,
    }
    context.update(overrides)
    resolve_isolated(context)
    context["hermes_agent_model_api_key"] = resolve("hermes_agent_model_api_key", context)
    return context


def _grammar_field_name(identity):
    environment = NativeEnvironment(undefined=StrictUndefined)
    environment.filters["dryvist.homelab.secret_path"] = _secret_path_filter()
    expression = """{{ {'service': 'llm-router', 'instance': hermes_agent_id,
                         'access': 'ro', 'kind': 'API_KEY'}
                      | dryvist.homelab.secret_path(form='field') }}"""
    return environment.from_string(expression).render(hermes_agent_id=identity)


def _source_task():
    tasks = yaml.safe_load((ROLE / "tasks/record_isolated_router_key_sources.yml").read_text())
    return next(
        task for task in tasks
        if task.get("name") == "Record the isolated identity router key sources"
    )


def _render_message(context):
    task = _source_task()
    environment = NativeEnvironment(undefined=StrictUndefined)
    environment.filters["dryvist.homelab.secret_path"] = _secret_path_filter()
    environment.filters["type_debug"] = type_debug
    environment.filters["bool"] = lambda value: (
        value if isinstance(value, bool) else str(value).strip().lower() in {"true", "yes", "on", "1"}
    )
    environment.globals["lookup"] = lambda kind, name: context.get("environment", {}).get(name, "")
    render_context = dict(context)
    for name, value in task.get("vars", {}).items():
        render_context[name] = (
            environment.from_string(value).render(**render_context)
            if isinstance(value, str) and "{{" in value
            else value
        )
    message = {
        name: environment.from_string(value).render(**render_context)
        if isinstance(value, str) and "{{" in value
        else value
        for name, value in task["ansible.builtin.debug"]["msg"].items()
    }
    return task, message


def _assert_message_types(message):
    assert set(message) == EXPECTED_FIELDS
    assert all(type(message[name]) is bool for name in BOOLEAN_FIELDS)
    assert all(type(message[name]) is str for name in TYPE_FIELDS)
    assert type(message["bao_map_len"]) is int


def _assert_source_values_are_absent(message, source_values):
    rendered = repr(message)
    if any(value and value in rendered for value in source_values):
        raise AssertionError("source key material appeared in the rendered message")


def test_isolated_router_source_evidence_reports_only_safe_types_and_matches():
    legacy_key = "l" * 24 + "\n"
    grammar_key = "g" * 24
    grammar_field = _grammar_field_name("tracker-x")
    context = _context(
        hermes_agent_bao={
            "tracker_x_llm_router_key": legacy_key,
            grammar_field: grammar_key,
        },
        openbao_secrets_by_domain={"tracker-x": {}},
        ai_agents={"tracker-x": {}},
        group_names=["managed_secrets_group"],
        openbao_secrets_agent_runtime_selected=True,
    )

    task, message = _render_message(context)

    assert task["when"] == "hermes_agent_is_isolated | bool"
    assert task["no_log"] is False
    _assert_message_types(message)
    assert message["env_set"] is False
    assert message["legacy_field_present"] is True
    assert message["grammar_field_present"] is True
    assert message["rendered_matches_env"] is False
    assert message["rendered_matches_legacy"] is True
    assert message["rendered_matches_grammar"] is False
    assert message["rendered_has_edge_whitespace"] is True
    assert message["legacy_has_edge_whitespace"] is True
    assert message["grammar_has_edge_whitespace"] is False
    assert message["rendered_type_is_string"] is True
    assert message["rendered_matches_master"] is False
    assert message["rendered_type"] == "str"
    assert message["legacy_type"] == "str"
    assert message["grammar_type"] == "str"
    assert message["rendered_len_eq_legacy_len"] is True
    assert message["rendered_len_eq_grammar_len"] is False
    assert message["rendered_matches_legacy_as_string"] is True
    assert message["rendered_matches_grammar_as_string"] is False
    assert message["rendered_len_gt_0"] is True
    assert message["identity_in_domain_map"] is True
    assert message["identity_in_ai_agents"] is True
    assert message["in_managed_secrets_group"] is True
    assert message["agent_runtime_selected"] is True
    assert message["bao_map_len"] == 2
    _assert_source_values_are_absent(message, [legacy_key, grammar_key])


def test_env_and_grammar_sources_match_raw_values_and_nonempty_master_key():
    env_key = "e" * 24 + "\n"
    legacy_key = "l" * 24
    grammar_field = _grammar_field_name("tracker-x")
    context = _context(
        hermes_agent_bao={
            "tracker_x_llm_router_key": legacy_key,
            grammar_field: env_key,
        },
        environment={"TRACKER_X_AGENT_MODEL_API_KEY": env_key},
        llm_router_master_key=env_key,
    )

    _, message = _render_message(context)

    _assert_message_types(message)
    assert message["env_set"] is True
    assert message["legacy_field_present"] is True
    assert message["grammar_field_present"] is True
    assert message["rendered_matches_env"] is True
    assert message["rendered_matches_legacy"] is False
    assert message["rendered_matches_grammar"] is True
    assert message["rendered_has_edge_whitespace"] is True
    assert message["legacy_has_edge_whitespace"] is False
    assert message["grammar_has_edge_whitespace"] is True
    assert message["rendered_matches_master"] is True
    assert message["rendered_len_eq_legacy_len"] is False
    assert message["rendered_len_eq_grammar_len"] is True
    assert message["rendered_matches_legacy_as_string"] is False
    assert message["rendered_matches_grammar_as_string"] is True
    _assert_source_values_are_absent(message, [env_key, legacy_key])


def test_empty_isolated_router_source_map_renders_empty_key_without_leaking_values():
    context = _context(llm_router_master_key="")

    _, message = _render_message(context)

    _assert_message_types(message)
    assert message["env_set"] is False
    assert message["legacy_field_present"] is False
    assert message["grammar_field_present"] is False
    assert message["rendered_matches_master"] is False
    assert message["rendered_type_is_string"] is True
    assert message["legacy_type"] == ""
    assert message["grammar_type"] == ""
    assert message["rendered_matches_legacy_as_string"] is True
    assert message["rendered_matches_grammar_as_string"] is True
    assert message["rendered_len_gt_0"] is False
    assert message["identity_in_domain_map"] is False
    assert message["identity_in_ai_agents"] is False
    assert message["in_managed_secrets_group"] is False
    assert message["agent_runtime_selected"] is False
    assert message["bao_map_len"] == 0
    _assert_source_values_are_absent(message, [])
