"""Tracker-agent hourly sweeps and daily reports, with fleet-free minutes.

The rows live in 45-tracker-agent-cron-jobs.yml and reach the gateway through
the ``hermes_agent_direct_cron_jobs`` join in 43-direct-cron-jobs-core.yml.
What is pinned here is the part the generic fleet tests cannot express for
these rows: each row names its agent's public router model, one switch gates
all rows, schedules avoid quarter-hour ticks and remain at least four minutes
apart, the nightly run fires once a day, and prompts come from the catalog.

The fleet-wide half of the minute choice — no start minute any other enabled
job already uses — is test_cron_stagger.py; the minutes in the defaults file
were chosen so both that guard and the assertions here hold together.
"""

from __future__ import annotations

from pathlib import Path

from _role_files import role_defaults
from jinja2 import Environment

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE = REPO_ROOT / "roles" / "hermes_agent"
DEFAULTS = role_defaults(ROLE)

_JINJA_ENV = Environment(autoescape=False)
_JINJA_ENV.filters["bool"] = bool  # an Ansible filter, not a plain-Jinja one

SWITCH = "hermes_agent_tracker_cron_enabled"

ROWS = {
    "vikunja-triage-sweep": {
        "schedule_var": "hermes_agent_tracker_triage_cron_schedule",
        "prompt_var": "hermes_agent_tracker_triage_cron_prompt",
        "model": "agent-vikunja-triage",
    },
    "vikunja-nightly-maintenance": {
        "schedule_var": "hermes_agent_tracker_nightly_cron_schedule",
        "prompt_var": "hermes_agent_tracker_nightly_cron_prompt",
        "model": "agent-vikunja-nightly",
    },
    "vikunja-windows-sweep": {
        "schedule_var": "hermes_agent_tracker_windows_cron_schedule",
        "prompt_var": "hermes_agent_tracker_windows_cron_prompt",
        "model": "agent-vikunja-windows",
    },
    "vikunja-due-today": {
        "schedule_var": "hermes_agent_tracker_due_today_cron_schedule",
        "prompt_var": "hermes_agent_tracker_nightly_cron_prompt",
        "model": "agent-vikunja-nightly",
    },
    "vikunja-stale-in-progress-nudge": {
        "schedule_var": "hermes_agent_tracker_stale_in_progress_cron_schedule",
        "prompt_var": "hermes_agent_tracker_triage_cron_prompt",
        "model": "agent-vikunja-triage",
    },
    "vikunja-daily-created-closed-report": {
        "schedule_var": "hermes_agent_tracker_daily_activity_cron_schedule",
        "prompt_var": "hermes_agent_tracker_nightly_cron_prompt",
        "model": "agent-vikunja-nightly",
    },
}

QUARTER_HOUR_MINUTES = {0, 15, 30, 45}


def _rows() -> dict[str, dict]:
    # The zammad-ops rows share this list; test_zammad_ops_cron_rows.py covers them.
    return {
        row["name"]: row
        for row in DEFAULTS["hermes_agent_tracker_cron_jobs"]
        if row["name"].startswith("vikunja-")
    }


def _render(value: object, **overrides) -> str:
    context = {**DEFAULTS, **overrides}
    return _JINJA_ENV.from_string(str(value)).render(**context).strip()


def _minute_of_day(schedule: str) -> set[int]:
    minute_field, hour_field = schedule.split()[:2]
    minutes = {int(part) for part in minute_field.split(",")}
    hours = set(range(24)) if hour_field == "*" else {
        int(part) for part in hour_field.split(",")
    }
    return {hour * 60 + minute for hour in hours for minute in minutes}


def test_rows_name_their_agent_model_prompt_and_shared_switch() -> None:
    rows = _rows()
    assert set(rows) == set(ROWS)
    for name, expected in ROWS.items():
        row = rows[name]
        assert row["schedule"] == "{{ " + expected["schedule_var"] + " }}"
        assert row["prompt_var"] == expected["prompt_var"]
        assert row["model"] == expected["model"]
        assert row["skill"] == ""
        assert row["enabled_toolsets"] == []
        assert row["deliver"] == "{{ hermes_agent_tracker_cron_deliver }}"
        assert row["enabled"] == "{{ hermes_agent_tracker_cron_enabled | bool }}"


def test_due_today_uses_the_nightly_clerk_variant() -> None:
    row = _rows()["vikunja-due-today"]
    assert row["model"] == "agent-vikunja-nightly"
    assert row["prompt_var"] == "hermes_agent_tracker_nightly_cron_prompt"


def test_the_shared_deliver_target_is_the_daily_status_row_expression() -> None:
    daily_status = next(
        row
        for row in DEFAULTS["hermes_agent_direct_cron_jobs_core"]
        if row["name"] == "{{ hermes_agent_daily_status_cron_name }}"
    )
    assert DEFAULTS["hermes_agent_tracker_cron_deliver"] == daily_status["deliver"]


def test_the_shared_switch_renders_all_rows_enabled_then_disabled() -> None:
    assert DEFAULTS[SWITCH] is True
    for row in _rows().values():
        assert _render(row["enabled"]) == "True"
        assert _render(row["enabled"], **{SWITCH: False}) == "False"


def test_every_row_takes_its_shared_keys_from_one_anchor() -> None:
    common = DEFAULTS["hermes_agent_tracker_cron_common"]
    source = (ROLE / "defaults" / "main" / "45-tracker-agent-cron-jobs.yml").read_text()
    # The six Vikunja rows, plus the zammad-ops anchor that merges the tracker anchor.
    assert source.count("<<: *tracker_cron_common") == len(ROWS) + 1
    for row in _rows().values():
        for key, value in common.items():
            assert row[key] == value, key


def test_moved_rows_run_on_vikunja_pm_and_their_root_copies_are_withdrawn() -> None:
    withdrawn = DEFAULTS["hermes_agent_tracker_moved_off_default_home_cron_names"]
    for name in ROWS:
        assert _rows()[name]["hermes_home"] == (
            "{{ hermes_agent_hermes_home }}/profiles/vikunja-pm"
        ), name
        assert name in withdrawn, name


def test_each_schedule_uses_one_non_quarter_hour_minute() -> None:
    for name in ROWS:
        schedule = _render(_rows()[name]["schedule"])
        minutes = {int(part) for part in schedule.split()[0].split(",")}
        assert len(minutes) == 1, f"{name}: {schedule!r} uses more than one minute"
        assert not minutes & QUARTER_HOUR_MINUTES, f"{name}: {schedule!r}"


def test_any_two_tracker_rows_start_at_least_four_minutes_apart() -> None:
    schedules = [
        sorted(_minute_of_day(_render(_rows()[name]["schedule"]))) for name in ROWS
    ]
    for index, first in enumerate(schedules):
        for second in schedules[index + 1 :]:
            for a in first:
                for b in second:
                    gap = min((a - b) % 1440, (b - a) % 1440)
                    assert gap >= 4, (
                        f"{first} vs {second}: minutes-of-day {a} and {b} "
                        f"are only {gap} apart"
                    )


def test_tracker_nightly_schedule_fires_once_a_day() -> None:
    schedule = _render(_rows()["vikunja-nightly-maintenance"]["schedule"])
    minute, hour, day, month, weekday = schedule.split()
    assert minute.isdigit(), schedule
    assert hour.isdigit(), schedule
    assert (day, month, weekday) == ("*", "*", "*"), schedule


def test_the_joined_fleet_list_carries_each_row_exactly_once() -> None:
    joined_names = [
        entry["name"] for entry in DEFAULTS["hermes_agent_direct_cron_jobs"]
    ]
    for name in ROWS:
        assert joined_names.count(name) == 1, name


def test_each_prompt_comes_from_the_prompt_catalog() -> None:
    sources = DEFAULTS["hermes_agent_catalog_prompt_sources"]
    for expected in ROWS.values():
        assert sources[expected["prompt_var"]]["prompt_file"].startswith("hermes-vikunja-")
