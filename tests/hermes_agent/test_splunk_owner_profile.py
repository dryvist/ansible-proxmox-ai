"""Splunk work runs on the identity that owns the Splunk system, never on an agent name."""

from __future__ import annotations

import ast
import re

import yaml
from jinja2 import Environment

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


def _operating_profile_guard() -> dict:
    main = yaml.safe_load((ROLE / "tasks" / "main.yml").read_text())
    return next(
        task
        for task in main
        if task.get("name") == "Keep each operating profile on the identity that owns its system"
    )


def _profile_names(profiles: list[dict]) -> set[str]:
    return {profile["name"] for profile in profiles}


def _systemless_profile_names() -> set[str]:
    return {
        profile["name"]
        for profile in DEFAULTS["hermes_agent_profiles"]
        if "system" not in profile
    }


def _profiles(identity: str, owners: dict[str, str]) -> list[dict]:
    context = dict(DEFAULTS, hermes_agent_id=identity, ai_agent_owner=owners)
    environment = Environment()
    context["hermes_agent_memory_bank_id"] = identity
    context["hermes_agent_splunk_memory_bank_id"] = environment.from_string(
        DEFAULTS["hermes_agent_splunk_memory_bank_id"]
    ).render(**context).strip()
    context["hermes_agent_vikunja_memory_bank_id"] = f"{identity}-vikunja"
    context["hermes_agent_profiles"] = [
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
        for profile in context["hermes_agent_profiles"]
    ]
    environment.filters["dict2items"] = lambda value: [
        {"key": key, "value": item} for key, item in value.items()
    ]
    environment.filters["items2dict"] = lambda values: {
        item["key"]: item["value"] for item in values
    }
    expression = _operating_profile_guard()["ansible.builtin.set_fact"]["hermes_agent_profiles"]
    return ast.literal_eval(environment.from_string(expression).render(**context).strip())


def _owned_job_names(identity: str, owners: dict[str, str]) -> set[str]:
    context = dict(DEFAULTS, hermes_agent_id=identity, ai_agent_owner=owners)
    env = Environment()
    jobs = ast.literal_eval(
        env.from_string(DEFAULTS["hermes_agent_direct_cron_jobs_owned"]).render(**context).strip()
    )
    return {env.from_string(job["name"]).render(**context) for job in jobs}


def test_the_splunk_owner_gets_its_system_profile_and_no_systemless_profiles():
    owners = {"splunk": OWNER}
    assert OWNER not in DEFAULTS["hermes_agent_job_identities_default"]
    profile_names = _profile_names(_profiles(OWNER, owners))
    expected_profile_names = {
        profile["name"]
        for profile in DEFAULTS["hermes_agent_profiles"]
        if profile.get("system") and owners.get(profile["system"]) == OWNER
    }
    assert profile_names == expected_profile_names
    assert SPLUNK_PROFILE in profile_names
    assert profile_names.isdisjoint(_systemless_profile_names())


def test_the_voice_learn_job_follows_the_style_owner_not_the_splunk_owner():
    owners = {"splunk": OWNER, "style": STYLE_OWNER}
    assert VOICE_LEARN_JOB in _owned_job_names(STYLE_OWNER, owners)
    assert VOICE_LEARN_JOB not in _owned_job_names(OWNER, owners)


def test_default_identities_get_systemless_profiles_when_splunk_has_an_owner():
    owners = {"splunk": OWNER}
    for identity in DEFAULTS["hermes_agent_job_identities_default"]:
        profile_names = _profile_names(_profiles(identity, owners))
        expected_profile_names = {
            profile["name"]
            for profile in DEFAULTS["hermes_agent_profiles"]
            if not profile.get("system") or not owners.get(profile["system"])
        }
        assert profile_names == expected_profile_names
        assert _systemless_profile_names() <= profile_names
        assert SPLUNK_PROFILE not in profile_names


def test_without_system_owners_default_identities_get_every_profile_and_job():
    default_identities = DEFAULTS["hermes_agent_job_identities_default"]
    for identity in default_identities:
        assert _profile_names(_profiles(identity, {})) == _profile_names(
            DEFAULTS["hermes_agent_profiles"]
        )
        assert SPLUNK_PROFILE in _profile_names(_profiles(identity, {}))
        assert VOICE_LEARN_JOB in _owned_job_names(identity, {})


def test_splunk_owner_profile_drops_its_agent_bank_key():
    owners = {"splunk": OWNER}
    profiles = _profiles(OWNER, owners)
    splunk_profile = next(profile for profile in profiles if profile["name"] == SPLUNK_PROFILE)

    assert "memory_bank_id" not in splunk_profile


def test_non_owner_default_identity_keeps_its_dedicated_splunk_bank_without_an_owner():
    profiles = _profiles(DEFAULT_IDENTITY, {})
    splunk_profile = next(profile for profile in profiles if profile["name"] == SPLUNK_PROFILE)

    assert splunk_profile["memory_bank_id"] == f"{DEFAULT_IDENTITY}-splunk"


def test_the_rule_keys_on_the_owned_system_and_not_on_an_agent_name():
    expression = _operating_profile_guard()["ansible.builtin.set_fact"]["hermes_agent_profiles"]
    # The only literal is the bank key; system names and identities come from data.
    literals = set(re.findall(r"'([^']*)'", expression)) - {"", "name", "key", "equalto"}
    assert literals == {"memory_bank_id"}
