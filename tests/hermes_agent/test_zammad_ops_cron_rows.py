"""zammad-ops scheduled runs: five rows on the zammad-ops profile home.

The rows sit in 45-tracker-agent-cron-jobs.yml beside the Vikunja rows. They
share the tracker anchor, but gate on the profile's own feature key so they
render only when the profile renders.
"""

from __future__ import annotations

from pathlib import Path

from _role_files import role_defaults
from jinja2 import Environment

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE = REPO_ROOT / "roles" / "hermes_agent"
DEFAULTS = role_defaults(ROLE)

GATE = "llm_router_hermes_zammad_ops_key_enabled"
SCHEDULES = {
    "zammad-ops-hourly-dedupe": "58 * * * *",
    "zammad-ops-morning-open-summary": "43 8 * * *",
    "zammad-ops-midday-stale-nudge": "43 12 * * *",
    "zammad-ops-evening-review": "29 18 * * *",
    "zammad-ops-nightly-cleanup": "53 2 * * *",
}
QUARTER_HOUR_MINUTES = {0, 15, 30, 45}

_JINJA_ENV = Environment(autoescape=False)
_JINJA_ENV.filters["bool"] = bool


def _rows() -> dict[str, dict]:
    return {
        row["name"]: row
        for row in DEFAULTS["hermes_agent_tracker_cron_jobs"]
        if row["name"].startswith("zammad-ops-")
    }


def _render(value: object, **overrides) -> str:
    context = {**DEFAULTS, GATE: False, **overrides}
    return _JINJA_ENV.from_string(str(value)).render(**context).strip()


def test_five_rows_with_the_briefed_schedules() -> None:
    rows = _rows()
    assert set(rows) == set(SCHEDULES)
    for name, schedule in SCHEDULES.items():
        assert _render(rows[name]["schedule"]) == schedule, name


def test_rows_run_on_the_profile_home_with_the_tracker_deliver_target() -> None:
    for name, row in _rows().items():
        assert row["hermes_home"] == "{{ hermes_agent_hermes_home }}/profiles/zammad-ops", name
        assert row["deliver"] == "{{ hermes_agent_tracker_cron_deliver }}", name
        assert row["model"] == "{{ hermes_agent_cron_model }}", name
        assert row["skill"] == "", name


def test_rows_render_only_when_the_profile_key_is_on() -> None:
    gate = DEFAULTS["hermes_agent_zammad_ops_cron_enabled"]
    assert GATE in gate
    for name, row in _rows().items():
        assert row["enabled"] == "{{ hermes_agent_zammad_ops_cron_enabled }}", name
    assert _render(gate) == "False"
    assert _render(gate, **{GATE: True}) == "True"


def test_schedules_avoid_quarter_hours_and_stay_four_minutes_apart() -> None:
    minutes = []
    for name in SCHEDULES:
        minute_field, hour_field = _render(_rows()[name]["schedule"]).split()[:2]
        assert int(minute_field) not in QUARTER_HOUR_MINUTES, name
        hour = int(hour_field) if hour_field != "*" else 0
        minutes.append(hour * 60 + int(minute_field))
    for index, first in enumerate(minutes):
        for second in minutes[index + 1 :]:
            gap = abs(first - second)
            assert min(gap, 1440 - gap) >= 4, (first, second)


def test_every_prompt_states_the_posting_rules() -> None:
    body = DEFAULTS["hermes_agent_zammad_ops_cron_prompt"]
    assert "Post only when something changed" in body
    assert "reply exactly [SILENT]" in body
    assert "24 hours" in body
    for name, row in _rows().items():
        assert row["prompt_var"] == "hermes_agent_zammad_ops_cron_prompt", name
        assert row["prompt_tail"].strip(), name
