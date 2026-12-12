"""A direct cron job never delivers, or fails, to its identity's main channel while the switch is on.

The rule is refuse_main_channel_target.yml, included per job by reconcile_direct_cron.yml
after it resolves the job's targets. These tests resolve the targets with the real set_fact
tasks, then run the guard's own tasks. Installed-job outcomes are in the read-back file, and
the enqueuer path is in its own file. The switch hermes_agent_refuse_main_channel_targets
defaults on for every identity but hermes.
"""
import yaml

from _cron_targets_shared import (
    FIXTURE, GUARD_FILE, ISSUES, MAIN, ROLE, _base, _direct, _direct_passes, _job, _shipped_job, _task, _value,
)


def test_hermes_is_not_checked_while_its_switch_is_off():
    job = _job(identities=["hermes"], deliver=f"slack:{MAIN}", failure_deliver=f"slack:{MAIN}")
    assert _direct_passes(job, identity="hermes")
    _, context = _direct(job, identity="hermes")
    assert context["hermes_agent_refuse_main_channel_targets"] is False


def test_the_failure_names_the_job_and_the_rejected_entry():
    message, _ = _direct(_job(deliver="slack:C0EXAMPLEALL:1700.1", failure_deliver="local"))
    assert message is not None
    assert "pulse" in message and "slack:C0EXAMPLEALL:1700.1" in message


def test_the_switch_turned_on_for_hermes_refuses_daily_summary():
    job = _shipped_job("daily-summary", identity="hermes")
    assert job["deliver"] == f"slack:{MAIN}"
    assert _direct_passes(job, identity="hermes")
    message, _ = _direct(job, identity="hermes", refuse=True)
    assert message is not None
    assert "daily-summary" in message and f"slack:{MAIN}" in message
