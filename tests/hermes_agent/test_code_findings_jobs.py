"""The findings jobs reach their tool servers but no shell, and the code jobs share one prompt opening."""

from __future__ import annotations

from _role_files import role_defaults
from test_profile_contract import ROLE_ROOT

PER_JOB = {"name", "schedule", "prompt_tail"}


def _jobs() -> list[dict]:
    return role_defaults(ROLE_ROOT)["hermes_agent_direct_cron_jobs_code_findings"]


def test_jobs_have_no_shell() -> None:
    # An empty list falls back to the profile's cron toolsets, which include the terminal.
    access = role_defaults(ROLE_ROOT)["hermes_agent_direct_cron_jobs_access_findings"]
    assert all(job["enabled_toolsets"] == ["todo"] for job in _jobs() + access)


def test_jobs_differ_only_in_their_run_specific_fields() -> None:
    first, second = _jobs()
    shared = lambda job: {key: value for key, value in job.items() if key not in PER_JOB}  # noqa: E731
    assert shared(first) == shared(second)
    assert first["prompt_tail"] != second["prompt_tail"]


def test_each_profile_reaches_splunk_and_one_tracker_tier() -> None:
    profiles = {p["name"]: p for p in role_defaults(ROLE_ROOT)["_hermes_agent_profiles_core"]}
    for name, tier in (("ansible-code", "vikunja_triage"), ("openbao-admin", "zammad_clerk")):
        profile = profiles[name]
        assert (profile["system"], profile["mcp"], profile["env"]) == ("splunk", ["splunk", tier], ["splunk"])
