"""Splunk work runs on the identity that owns the Splunk system, never on an agent name."""

from __future__ import annotations

import ast
import re

import yaml
from jinja2 import Environment, StrictUndefined

from _pepper_identity_shared import ROLE
from _role_files import role_defaults

DEFAULTS = role_defaults(ROLE)
SPLUNK_PROFILE = "splunk-admin"
VOICE_LEARN_JOB = "voice-learn"
# The second identity is a placeholder — the rule is keyed on the owned system,
# so no real agent name appears here. DEFAULT_IDENTITY is the role's own default
# job identity, the one that keeps Splunk work while nobody owns it.
OWNER = "agent-b"
STYLE_OWNER = "agent-c"
DEFAULT_IDENTITY = "hermes"


def _splunk_profile_guard() -> dict:
    main = yaml.safe_load((ROLE / "tasks" / "main.yml").read_text())
    return next(
        task
        for task in main
        if task.get("name") == "Keep the SIEM profile off an identity that does not own Splunk"
    )


def _gateway_bank_guard() -> dict:
    profiles = yaml.safe_load((ROLE / "tasks" / "profiles.yml").read_text())
    return next(
        task
        for task in profiles
        if task.get("name") == "Refuse a profile memory bank that the agentgateway key would override"
    )


def _profiles(identity: str, owners: dict[str, str]) -> list[dict]:
    context = dict(DEFAULTS, hermes_agent_id=identity, ai_agent_owner=owners)
    expression = _splunk_profile_guard()["ansible.builtin.set_fact"]["hermes_agent_profiles"]
    return ast.literal_eval(Environment().from_string(expression).render(**context).strip())


def _render_profile_banks(profiles: list[dict], identity: str, owners: dict[str, str]) -> list[dict]:
    context = {
        "hermes_agent_id": identity,
        "hermes_agent_memory_bank_id": identity,
        "hermes_agent_splunk_memory_bank_id": Environment().from_string(
            DEFAULTS["hermes_agent_splunk_memory_bank_id"]
        ).render(
            hermes_agent_id=identity,
            hermes_agent_memory_bank_id=identity,
            ai_agent_owner=owners,
        ).strip(),
        "hermes_agent_vikunja_memory_bank_id": f"{identity}-vikunja",
    }
    environment = Environment()
    return [
        {
            **profile,
            **(
                {
                    "memory_bank_id": environment.from_string(profile["memory_bank_id"])
                    .render(**context)
                    .strip()
                }
                if isinstance(profile.get("memory_bank_id"), str)
                else {}
            ),
        }
        for profile in profiles
    ]


def _owned_job_names(identity: str, owners: dict[str, str]) -> set[str]:
    context = dict(DEFAULTS, hermes_agent_id=identity, ai_agent_owner=owners)
    env = Environment()
    jobs = ast.literal_eval(
        env.from_string(DEFAULTS["hermes_agent_direct_cron_jobs_owned"]).render(**context).strip()
    )
    return {env.from_string(job["name"]).render(**context) for job in jobs}


def test_the_splunk_owner_gets_the_siem_profile():
    owners = {"splunk": OWNER}
    assert SPLUNK_PROFILE in [profile["name"] for profile in _profiles(OWNER, owners)]


def test_the_voice_learn_job_follows_the_style_owner_not_the_splunk_owner():
    owners = {"splunk": OWNER, "style": STYLE_OWNER}
    assert VOICE_LEARN_JOB in _owned_job_names(STYLE_OWNER, owners)
    assert VOICE_LEARN_JOB not in _owned_job_names(OWNER, owners)


def test_an_identity_that_does_not_own_splunk_does_not_get_the_siem_profile():
    owners = {"splunk": OWNER}
    assert SPLUNK_PROFILE not in [profile["name"] for profile in _profiles(DEFAULT_IDENTITY, owners)]
    # Every other profile survives the filter untouched.
    assert [profile["name"] for profile in _profiles(DEFAULT_IDENTITY, owners)] == [
        profile["name"]
        for profile in _profiles(OWNER, owners)
        if profile["name"] != SPLUNK_PROFILE
    ]


def test_with_no_owner_the_default_identities_keep_the_profile_and_the_job():
    default_identities = DEFAULTS["hermes_agent_job_identities_default"]
    for identity in default_identities:
        assert SPLUNK_PROFILE in [profile["name"] for profile in _profiles(identity, {})]
        assert VOICE_LEARN_JOB in _owned_job_names(identity, {})


def test_splunk_owner_gateway_guard_normalizes_only_its_assertion_view():
    owners = {"splunk": OWNER}
    profiles = _render_profile_banks(_profiles(OWNER, owners), OWNER, owners)
    splunk_profile = next(profile for profile in profiles if profile["name"] == SPLUNK_PROFILE)
    other_profile = next(profile for profile in profiles if profile["name"] == "homelab-admin")
    guard_task = _gateway_bank_guard()
    environment = Environment()
    environment.filters["dict2items"] = lambda value: [
        {"key": key, "value": item} for key, item in value.items()
    ]
    environment.filters["items2dict"] = lambda values: {
        item["key"]: item["value"] for item in values
    }
    profile_view = environment.from_string(
        guard_task["vars"]["hermes_agent_profile_gateway_guard"]
    )
    normalized_splunk_profile = ast.literal_eval(
        profile_view.render(item=splunk_profile, hermes_agent_memory_bank_id=OWNER).strip()
    )
    normalized_other_profile = ast.literal_eval(
        profile_view.render(item=other_profile, hermes_agent_memory_bank_id=OWNER).strip()
    )

    assertion = guard_task["ansible.builtin.assert"]["that"][0]
    guard = Environment(undefined=StrictUndefined).from_string("{{ " + assertion + " }}")
    gateway_key = "fixture-agent-gateway-key"

    assert splunk_profile["memory_bank_id"] == OWNER
    assert "memory_bank_id" not in normalized_splunk_profile
    assert guard.render(
        hermes_agent_profile_gateway_guard=normalized_splunk_profile,
        hermes_agent_memory_gateway_key=gateway_key,
    ) == "True"
    assert normalized_other_profile["memory_bank_id"] == other_profile["memory_bank_id"]
    assert guard.render(
        hermes_agent_profile_gateway_guard=normalized_other_profile,
        hermes_agent_memory_gateway_key=gateway_key,
    ) == "False"


def test_the_rule_keys_on_the_owned_system_and_not_on_an_agent_name():
    expression = _splunk_profile_guard()["ansible.builtin.set_fact"]["hermes_agent_profiles"]
    # The only literals the rule may name are the owned system and the profile
    # that carries the Splunk work — never an identity. `name`/`equalto` are the
    # filter's own arguments.
    literals = set(re.findall(r"'([^']*)'", expression)) - {"", "name", "equalto"}
    assert literals == {"splunk", SPLUNK_PROFILE}
