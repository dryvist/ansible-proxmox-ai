"""Pins the concrete, mechanically-checkable claims from the 2026-08-01 kanban audit.

Four changes, each with a specific way to regress silently:

1. The splunk-digest kanban card is REMOVED (not paused). Its old memory key
   ("splunk-digest-last") was recalled by hermes-splunk-triage's catalog
   prompt as a dangling read once nothing wrote it any more — fixed in
   jpe-ai-agents/ai-llm-prompts, guarded here at converge time too (assert.yml).
   A re-add of the card (or its vars) without also re-checking that prompt
   would reopen the same trap.
2. splunk-parsing-quality-v2 (direct cron) is retired in favour of the
   splunk-parsing card — a 1-for-1 swap on the same daily cadence, not
   a throughput increase — because its fixed SPL queried the proven
   stale/near-empty `index=network`. The retirement is finished: the
   `cron pause` task and the per-store `cron list` that fed it are gone,
   and this test pins both the disabled entry and that removal.
3. The new fleet-health card exists, is assigned to the default profile
   (cross-domain/meta, same home as review/daily-summary), and starts paused
   like every new card.
4. daily-summary's prompt no longer references daily-operator-summary-v2's
   saved memory key for Splunk ingest volume (that job is retired and the key
   is never written) — it runs one bounded query of its own instead. See
   test_daily_summary_vikunja_zammad.py for the later Vikunja/Zammad ranking
   additions to this same prompt.

Runs bare (`python3 tests/hermes_agent/test_kanban_native_cron_reframe.py`) or
under pytest. Plain asserts, no fixtures, no framework.
"""
from pathlib import Path

import yaml
from _role_files import role_defaults, role_tasks_text

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULTS_PATH = REPO_ROOT / "roles" / "hermes_agent"
TASKS_PATH = REPO_ROOT / "roles" / "hermes_agent"


def _defaults():
    return role_defaults(DEFAULTS_PATH)


def _direct_crons():
    return {j["name"]: j for j in _defaults()["hermes_agent_direct_cron_jobs"]}


def test_splunk_digest_card_is_fully_removed() -> None:
    defaults = _defaults()
    # hermes_agent_kanban_cards no longer exists at all (18/18 native-cron
    # reframe); hermes_agent_kanban_paused_jobs is gone too. The vars-gone
    # assertions below prove the retired card cannot come back through either
    # door.
    assert "hermes_agent_kanban_cards" not in defaults
    assert "hermes_agent_splunk_digest_cron_name" not in defaults
    assert "hermes_agent_splunk_digest_cron_schedule" not in defaults
    assert "hermes_agent_splunk_digest_cron_prompt_file" not in defaults
    # The prompt-loading set_fact for the removed card must be gone too, or a
    # converge quietly keeps building an unused catalog lookup.
    tasks = role_tasks_text(TASKS_PATH)
    assert "hermes_agent_splunk_digest_cron_prompt" not in tasks


def test_splunk_triage_prompt_regression_guard_exists() -> None:
    # The converge-time promotion of the dangling-memory-key check. Lives in
    # tasks/main.yml (not assert.yml): it checks the RENDERED catalog prompt
    # text, which only exists after the "Load active Hermes prompts" set_fact
    # runs, later than assert.yml's Layer-1 checks. Structural: proves the
    # guard task exists and names the right var and dead key, not that it
    # currently passes (that needs the rendered catalog prompt, which this
    # repo does not fetch).
    tasks_text = role_tasks_text(TASKS_PATH)
    assert "Assert the Splunk triage prompt does not recall a dead job's memory key" in tasks_text
    assert "hermes_agent_splunk_triage_cron_prompt" in tasks_text
    assert "splunk-digest-last" in tasks_text


def test_splunk_parsing_quality_v2_is_retired_in_favour_of_the_direct_cron() -> None:
    """Native-cron reframe: the replacement is no longer a Kanban card. It is
    now hermes_agent_splunk_parsing_cron_name, a plain daily direct-cron job
    (hermes_agent_direct_cron_jobs). `replaced_by_card` is gone from the
    retired -v2 entry too — nothing reads that field any more; the pairing
    lives only in this entry's own comment.
    """
    direct = _direct_crons()
    job = direct["splunk-parsing-quality-v2"]
    assert job["enabled"] is False
    assert "replaced_by_card" not in job

    assert "{{ hermes_agent_splunk_parsing_cron_name }}" in direct, (
        "splunk-parsing must exist as its replacement direct-cron job"
    )

    # The retirement is finished: the pause task and the per-store `cron list`
    # that drove it skipped on every converge and were removed. Pin the flag
    # and name vars gone so neither they nor the expensive listing can creep
    # back without this test asking why.
    tasks = role_tasks_text(TASKS_PATH)
    defaults = _defaults()
    assert "hermes_agent_retire_splunk_parsing_v2" not in tasks
    assert "hermes_agent_retire_splunk_parsing_v2" not in defaults
    assert "hermes_agent_retired_splunk_parsing_v2_cron_name" not in tasks
    assert "hermes_agent_retired_splunk_parsing_v2_cron_name" not in defaults


def test_fleet_health_card_exists_and_is_lifted() -> None:
    """fleet-health was created paused (2026-08-01) and LIFTED (2026-08-02).

    This assertion was inverted deliberately, not relaxed to make a change
    pass. The card was added paused as the recommended next throttle lift;
    the preconditions it waited on were then measured on the guest — the
    brain serving consecutive real completions in 0-1s after the warmup
    contention was resolved, and both hermes-brain-watchdog.timer and
    fabric-watchdog.timer reporting enabled AND active. The pause was a
    state to exit, not an invariant to hold, so the test now pins the exit.

    Native-cron reframe: fleet-health is no longer a Kanban card. It is now a
    plain hermes_agent_direct_cron_jobs entry, so "lifted" means its `enabled`
    is a real Jinja gate (not the retired -v2 style literal `false`) and there
    is no separate paused-jobs list left to re-check it against. What stays
    invariant is everything that makes the lift cheap and safe: weekly
    cadence, no skill, read-only over `kanban runs`.
    """
    direct = _direct_crons()
    job = direct.get("{{ hermes_agent_fleet_health_cron_name }}")
    assert job is not None, "fleet-health job is missing from hermes_agent_direct_cron_jobs"
    assert job["skill"] == ""
    assert job["enabled"] != False, (  # noqa: E712 — distinguishing Jinja str from literal False
        "fleet-health is deliberately lifted; a literal False re-pauses it"
    )

    defaults = _defaults()
    assert defaults["hermes_agent_fleet_health_cron_name"] == "fleet-health"

    # The lift is only defensible while the card stays weekly. An hourly
    # cadence here would put real pressure on the single serving slot.
    schedule = defaults["hermes_agent_fleet_health_cron_schedule"]
    assert schedule.split()[-1] not in ("*", "?"), (
        f"fleet-health must stay weekly to justify being unpaused, got {schedule!r}"
    )

    prompt = defaults["hermes_agent_fleet_health_cron_prompt"]
    assert "kanban runs" in prompt
    assert "fleet-health-last" in prompt
    # Must never prescribe touching serving infrastructure — the whole point
    # is a read-only reliability signal, not a remediation action.
    assert "restart" in prompt and "never" in prompt


def test_daily_summary_no_longer_depends_on_the_retired_v2_job() -> None:
    """daily-operator-summary-v2 is disabled (see 120-docs-and-review-crons.yml
    history) and writes "daily-operator-summary-last" nowhere any more — a
    prompt that still recalled it would silently always find nothing. The
    Splunk ingest-volume figure this job used to defer to that job for is now
    a single bounded query daily-summary runs itself.
    """
    prompt = _defaults()["hermes_agent_summary_cron_prompt"]
    assert "daily-operator-summary-last" not in prompt
    assert "daily-operator-summary-v2" not in prompt
    assert "ingest volume" in prompt


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
