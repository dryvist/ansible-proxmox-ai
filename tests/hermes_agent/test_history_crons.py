"""Contract checks for the session-follow-up and stale-work crons.

Both jobs are declared as data in 149-*.yml and reassembled into
hermes_agent_direct_cron_jobs by 43-direct-cron-jobs-core.yml.
"""

from __future__ import annotations

from pathlib import Path

from _prompt_catalog import catalog_files
from _role_files import role_defaults

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def test_stale_work_job_runs_read_only_on_the_orchestrator_profile() -> None:
    # The prompt body is resolved from the floating v1 catalog during tests.
    defaults = role_defaults(ROLE_ROOT)
    job = next(
        job for job in defaults["hermes_agent_direct_cron_jobs"]
        if job["name"] == "orchestrator-stale-work"
    )
    assert job["hermes_home"].endswith("/profiles/{{ hermes_agent_kanban_orchestrator_profile }}")
    assert "hermes_agent_kanban_orchestrator_profile" in job["deliver"]
    assert "hermes_agent_kanban_orchestrator_profile in" in job["enabled"]
    assert job["prompt_var"] == "hermes_agent_orchestrator_stale_work_cron_prompt"
    prompt_file = defaults["hermes_agent_orchestrator_stale_work_cron_prompt_file"]
    prompt = catalog_files(defaults["hermes_agent_prompts_flake_ref"])[prompt_file]
    assert "you never change" in " ".join(prompt.split())


def test_the_session_followups_job_is_in_the_aggregate_with_its_catalog_prompt() -> None:
    defaults = role_defaults(ROLE_ROOT)
    job = next(job for job in defaults["hermes_agent_direct_cron_jobs"] if job["name"] == "session-followups")
    assert job["prompt_var"] == "hermes_agent_session_followups_cron_prompt"
    prompt_file = defaults["hermes_agent_session_followups_cron_prompt_file"]
    assert prompt_file in catalog_files(defaults["hermes_agent_prompts_flake_ref"])
