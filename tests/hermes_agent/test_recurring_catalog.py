"""Contract checks for the recurring-job catalog: pricing-diff, backlog-sweep and model-routing-review."""
from pathlib import Path

from _role_files import role_defaults

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE = REPO_ROOT / "roles" / "hermes_agent"
DEFAULTS = role_defaults(ROLE)

NEW_JOB_NAME_VARS = {
    "hermes_agent_pricing_diff_cron_name",
    "hermes_agent_backlog_sweep_cron_name",
}


def _job(name_var):
    wanted = "{{ " + name_var + " }}"
    for job in DEFAULTS["hermes_agent_direct_cron_jobs"]:
        if job["name"] == wanted:
            return job
    raise AssertionError(f"no catalog entry has name {wanted!r}")


def test_both_jobs_are_in_the_reassembled_catalog():
    for name_var in NEW_JOB_NAME_VARS:
        _job(name_var)  # raises if missing


def test_every_new_job_has_a_five_field_cron_schedule():
    for name_var in NEW_JOB_NAME_VARS:
        schedule_var = name_var.replace("_cron_name", "_cron_schedule")
        schedule = DEFAULTS[schedule_var]
        assert len(schedule.split()) == 5, (schedule_var, schedule)


def test_pricing_diff_never_touches_the_model_registry():
    prompt = DEFAULTS["hermes_agent_pricing_diff_cron_prompt"]
    assert "openrouter.ai/api/v1/models" in prompt
    assert "Never propose or attempt to edit the router registry" in prompt


def test_backlog_sweep_never_closes_what_it_did_not_create():
    prompt = DEFAULTS["hermes_agent_backlog_sweep_cron_prompt"]
    assert "NEVER close, resolve, or move a ticket to pending-close yourself" in prompt
    assert "Vikunja items are out of scope for this job today" in prompt, (
        "no profile has Vikunja read access yet — this must stay honest about that")


def test_model_routing_review_is_in_the_reassembled_catalog_with_a_five_field_schedule():
    _job("hermes_agent_model_routing_review_cron_name")  # raises if missing
    schedule = DEFAULTS["hermes_agent_model_routing_review_cron_schedule"]
    assert len(schedule.split()) == 5, schedule


def test_model_routing_review_stays_observe_only():
    prompt = DEFAULTS["hermes_agent_model_routing_review_cron_prompt"]
    assert "ABSOLUTE SCOPE LIMIT" in prompt
    assert "Do not attempt to deploy, configure, or modify any of these tools" in prompt


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    for test in tests:
        test()
        print(f"ok  {test.__name__}")
    print(f"\n{len(tests)} checks passed")
