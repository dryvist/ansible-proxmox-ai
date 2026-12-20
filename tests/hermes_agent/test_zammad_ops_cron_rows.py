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
    context = {**DEFAULTS, GATE: False, "bao_apps_secrets": {}, **overrides}
    return _JINJA_ENV.from_string(str(value)).render(**context).strip()


def test_five_rows_with_the_briefed_schedules() -> None:
    rows = _rows()
    assert set(rows) == set(SCHEDULES)
    for name, schedule in SCHEDULES.items():
        assert _render(rows[name]["schedule"]) == schedule, name


def test_rows_run_on_the_profile_home_with_the_profile_channel() -> None:
    for name, row in _rows().items():
        assert row["hermes_home"] == "{{ hermes_agent_hermes_home }}/profiles/zammad-ops", name
        assert row["deliver"] == "{{ hermes_agent_zammad_ops_cron_deliver }}", name
        assert row["model"] == "{{ hermes_agent_cron_model }}", name
        assert row["skill"] == "", name


def test_delivery_is_the_zammad_ops_entry_of_the_profile_channel_map() -> None:
    deliver = DEFAULTS["hermes_agent_zammad_ops_cron_deliver"]
    assert _render(deliver, hermes_agent_slack_profile_deliver_targets={}) == ""
    channel = {"zammad-ops": "slack:C_ZAMMAD_OPS"}
    assert _render(deliver, hermes_agent_slack_profile_deliver_targets=channel) == "slack:C_ZAMMAD_OPS"


def test_rows_render_only_with_the_profile_key_and_a_profile_channel() -> None:
    gate = DEFAULTS["hermes_agent_zammad_ops_cron_enabled"]
    assert GATE in gate
    for name, row in _rows().items():
        assert row["enabled"] == "{{ hermes_agent_zammad_ops_cron_enabled }}", name
    assert _render(gate, **{GATE: False}, hermes_agent_slack_profile_deliver_targets={"zammad-ops": "slack:C"}) == "False"
    assert _render(gate, **{GATE: True}, hermes_agent_slack_profile_deliver_targets={}) == "False"
    delivery = {"zammad-ops": "slack:C"}
    assert _render(gate, **{GATE: True}, hermes_agent_slack_profile_deliver_targets=delivery) == "False"
    assert _render(
        gate,
        **{GATE: True},
        hermes_agent_slack_profile_deliver_targets=delivery,
        bao_apps_secrets={"hermes_zammad_ops_llm_router_key": "profile-key"},
    ) == "True"


def test_schedules_avoid_quarter_hours_and_stay_four_minutes_apart() -> None:
    occurrences = []
    for name in SCHEDULES:
        minute_field, hour_field = _render(_rows()[name]["schedule"]).split()[:2]
        assert int(minute_field) not in QUARTER_HOUR_MINUTES, name
        hours = range(24) if hour_field == "*" else (int(hour_field),)
        occurrences.extend(
            (hour * 60 + int(minute_field), name) for hour in hours
        )
    for index, (first_minute, first_name) in enumerate(occurrences):
        for second_minute, second_name in occurrences[index + 1 :]:
            gap = abs(first_minute - second_minute)
            gap = min(gap, 1440 - gap)
            assert gap >= 4, (
                first_name,
                first_minute,
                second_name,
                second_minute,
                gap,
            )


def test_each_row_points_at_its_catalog_prompt() -> None:
    sources = DEFAULTS["hermes_agent_catalog_prompt_sources"]
    for name, row in _rows().items():
        kind = name.split("-")[2]
        assert row["prompt_var"] == f"hermes_agent_zammad_ops_{kind}_cron_prompt", name
        assert "prompt_tail" not in row, name
        assert sources[row["prompt_var"]]["prompt_file"] == f"hermes-zammad-ops-{kind}.md", name
