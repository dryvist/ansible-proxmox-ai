"""The code-findings jobs reach their tool servers but no shell, and share one prompt opening."""

from __future__ import annotations

from _role_files import role_defaults
from test_profile_contract import ROLE_ROOT

PER_JOB = {"name", "schedule", "prompt_tail", "hermes_home", "enabled"}


def _jobs() -> list[dict]:
    return role_defaults(ROLE_ROOT)["hermes_agent_direct_cron_jobs_code_findings"]


def test_jobs_have_no_shell() -> None:
    # An empty list falls back to the profile's cron toolsets, which include the terminal.
    assert all(job["enabled_toolsets"] == ["todo"] for job in _jobs())


def test_jobs_differ_only_in_their_run_specific_fields() -> None:
    jobs = _jobs()
    shared = [{key: value for key, value in job.items() if key not in PER_JOB} for job in jobs]
    assert all(fields == shared[0] for fields in shared)
    assert len({job["prompt_tail"] for job in jobs}) == len(jobs)


def test_every_job_names_the_repository_for_its_task() -> None:
    assert all("fix_repo" in job["prompt_tail"] for job in _jobs())


def test_each_profile_searches_splunk_and_files_through_the_triage_tier() -> None:
    profiles = {profile["name"]: profile for profile in role_defaults(ROLE_ROOT)["_hermes_agent_profiles_core"]}
    for job in _jobs():
        profile = profiles[job["hermes_home"].rsplit("/", 1)[-1]]
        assert (profile["system"], profile["env"]) == ("splunk", ["splunk"])
        assert {"splunk", "vikunja_triage"} <= set(profile["mcp"])
