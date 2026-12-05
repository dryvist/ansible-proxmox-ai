"""The three tracker-agent schedules: one fixed prompt each, fleet-free minutes.

The rows live in 45-tracker-agent-cron-jobs.yml and reach the gateway through
the ``hermes_agent_direct_cron_jobs`` join in 43-direct-cron-jobs-core.yml.
What is pinned here is the part the generic fleet tests cannot express for
three specific rows: each row runs inside its own profile with no model
override and the profile's locked toolsets, delivers to its profile's Slack route,
is gated on one shared readiness value plus that route, keeps its schedule
off the quarter-hour ticks and at least four minutes from the others, and
takes its prompt from a prompt catalog file.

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
        "profile": "vikunja-triage",
    },
    "vikunja-nightly-maintenance": {
        "schedule_var": "hermes_agent_tracker_nightly_cron_schedule",
        "prompt_var": "hermes_agent_tracker_nightly_cron_prompt",
        "profile": "vikunja-nightly",
    },
    "vikunja-windows-sweep": {
        "schedule_var": "hermes_agent_tracker_windows_cron_schedule",
        "prompt_var": "hermes_agent_tracker_windows_cron_prompt",
        "profile": "vikunja-windows",
    },
}

QUARTER_HOUR_MINUTES = {0, 15, 30, 45}


def _rows() -> dict[str, dict]:
    return {row["name"]: row for row in DEFAULTS["hermes_agent_tracker_cron_jobs"]}


def _render(value: object, **overrides) -> str:
    context = {**DEFAULTS, **overrides}
    return _JINJA_ENV.from_string(str(value)).render(**context).strip()


def _row_minutes(schedule: str) -> set[int]:
    minute_field, hour_field = schedule.split()[0], schedule.split()[1]
    assert hour_field == "*", f"{schedule!r} must fire in every hour"
    return {int(part) for part in minute_field.split(",")}


def test_the_three_rows_use_their_profile_and_keep_their_prompt_schedule() -> None:
    rows = _rows()
    assert set(rows) == set(ROWS)
    for name, expected in ROWS.items():
        row = rows[name]
        assert row["schedule"] == "{{ " + expected["schedule_var"] + " }}"
        assert row["prompt_var"] == expected["prompt_var"]
        assert row["hermes_home"] == (
            "{{ hermes_agent_hermes_home }}/profiles/" + expected["profile"]
        )
        # No model override: the profile's own model runs the job.
        assert "model" not in row
        # The locked API surface: todo plus the profile's one MCP server. An
        # empty list would be zero toolsets, and no list would fall back to
        # Hermes' broad cron default, since locked profiles render no cron line.
        assert row["enabled_toolsets"] == ["todo", expected["profile"].replace("-", "_")]
        assert row["skill"] == ""
        assert row["deliver"] == (
            "{{ hermes_agent_slack_profile_deliver_targets.get('"
            + expected["profile"]
            + "', '') }}"
        )


def _ready_context(routes: dict[str, str], **overrides) -> dict:
    context = {
        "llm_router_hermes_vikunja_clerk_variants_enabled": True,
        "hermes_agent_slack_bot_token": "configured",
        "hermes_agent_slack_app_token": "configured",
        "hermes_agent_slack_profile_deliver_targets": routes,
        **overrides,
    }
    context["hermes_agent_tracker_cron_ready"] = _render(
        DEFAULTS["hermes_agent_tracker_cron_ready"], **context
    ) == "True"
    return context


def test_rows_require_the_shared_switch_profile_gate_and_slack_route() -> None:
    assert DEFAULTS[SWITCH] is True
    routes = {
        expected["profile"]: "slack:configured"
        for expected in ROWS.values()
    }
    ready = _ready_context(routes)
    for name, expected in ROWS.items():
        row = _rows()[name]
        assert _render(row["enabled"], **ready) == "True"
        assert _render(row["enabled"], **_ready_context(routes, **{SWITCH: False})) == "False"
        assert _render(
            row["enabled"],
            **_ready_context(
                routes, llm_router_hermes_vikunja_clerk_variants_enabled=False
            ),
        ) == "False"
        assert _render(
            row["enabled"], **_ready_context(routes, hermes_agent_slack_bot_token="")
        ) == "False"
        assert _render(
            row["enabled"],
            **{
                **ready,
                "hermes_agent_slack_profile_deliver_targets": {
                    key: value
                    for key, value in routes.items()
                    if key != expected["profile"]
                },
            },
        ) == "False"
        assert _render(
            row["enabled"],
            **{
                **ready,
                "hermes_agent_slack_profile_deliver_targets": {
                    **routes,
                    expected["profile"]: "slack:",
                },
            },
        ) == "False"


def test_each_schedule_fires_once_an_hour_off_the_quarter_hour() -> None:
    for name in ROWS:
        schedule = _render(_rows()[name]["schedule"])
        minutes = _row_minutes(schedule)
        assert len(minutes) == 1, f"{name}: {schedule!r} is not an hourly cadence"
        assert not minutes & QUARTER_HOUR_MINUTES, f"{name}: {schedule!r}"


def test_any_two_tracker_rows_start_at_least_four_minutes_apart() -> None:
    schedules = [
        sorted(_row_minutes(_render(_rows()[name]["schedule"]))) for name in ROWS
    ]
    for index, first in enumerate(schedules):
        for second in schedules[index + 1 :]:
            for a in first:
                for b in second:
                    gap = min((a - b) % 60, (b - a) % 60)
                    assert gap >= 4, (
                        f"{first} vs {second}: minutes {a:02d} and {b:02d} "
                        f"are only {gap} apart"
                    )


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
