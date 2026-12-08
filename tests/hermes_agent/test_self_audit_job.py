"""The self-audit direct-cron entry and its reconcile guard stay wired."""
from __future__ import annotations

import re
from pathlib import Path

import yaml
from jinja2 import Environment
from jinja2.nativetypes import NativeEnvironment

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE = REPO_ROOT / "roles" / "hermes_agent"
DEFAULTS_ROOT = ROLE / "defaults" / "main"
DEFAULTS = {}
for _path in sorted(DEFAULTS_ROOT.glob("*.yml")):
    DEFAULTS.update(yaml.safe_load(_path.read_text()) or {})

_JINJA_ENV = Environment(autoescape=False)


def _render(value: str) -> str:
    return _JINJA_ENV.from_string(value).render(**DEFAULTS)


def _self_audit_job() -> dict:
    jobs = [
        job for job in _direct_jobs()
        if _render(job["name"]) == DEFAULTS["hermes_agent_self_audit_cron_name"]
    ]
    assert len(jobs) == 1, (
        f"expected exactly one self-audit entry in hermes_agent_direct_cron_jobs, "
        f"found {len(jobs)}"
    )
    return jobs[0]


def _direct_jobs() -> list[dict]:
    aggregate = NativeEnvironment(autoescape=False).from_string(
        DEFAULTS["hermes_agent_direct_cron_jobs"]
    ).render(**DEFAULTS)
    assert isinstance(aggregate, list)
    return aggregate


def _expand_field(field: str, span: int) -> set[int]:
    out: set[int] = set()
    for part in field.split(","):
        if part == "*":
            out.update(range(span))
        elif part.startswith("*/"):
            out.update(range(0, span, int(part[2:])))
        elif "-" in part:
            lo, hi = part.split("-")
            out.update(range(int(lo), int(hi) + 1))
        elif part.isdigit():
            out.add(int(part))
    return out


def _minutes(expr: str) -> set[int]:
    minute_field, hour_field = expr.split()[0], expr.split()[1]
    return {h * 60 + m
            for h in _expand_field(hour_field, 24)
            for m in _expand_field(minute_field, 60)}


def test_job_entry_is_present_and_correctly_shaped():
    job = _self_audit_job()
    assert _render(job["schedule"]) == DEFAULTS["hermes_agent_self_audit_cron_schedule"]
    assert _render(job["prompt_file"]) == "hermes-self-audit.md"
    assert job["skill"] == ""
    assert job["enabled_toolsets"] == "{{ hermes_agent_slack_toolsets }}"
    assert job["deliver"] == "slack:{{ hermes_agent_slack_status_channel }}"


def test_enabled_gate_requires_its_inputs():
    gate = DEFAULTS["hermes_agent_self_audit_cron_enabled"]
    for needle in ("hermes_agent_self_audit_enabled | bool",
                   "hermes_agent_slack_status_channel | length > 0",
                   "hermes_agent_slack_bot_token",
                   "hermes_agent_slack_app_token"):
        assert needle in gate, f"enabled gate does not require {needle}"
    assert "hindsight_service_enabled" not in gate
    assert "hermes_agent_splunk" not in gate
    assert "hermes_agent_slack_home_channel" not in gate


def test_create_guards_match_the_complete_cron_name_field():
    tasks = yaml.safe_load((ROLE / "tasks" / "reconcile_direct_cron.yml").read_text())
    plan = next(task for task in yaml.safe_load((ROLE / "tasks" / "reconcile_direct_cron_plan.yml").read_text())
                if task["name"] == "Direct cron | Plan every job")
    installed = plan["ansible.builtin.set_fact"]["hermes_agent_direct_plan_entry"]["installed"]
    assert all(token in installed for token in ("regex_search", "regex_escape", "Name:", "^", "$"))
    create_tasks = [
        task for task in tasks if task["name"].startswith("Direct cron | Create")
    ]
    assert len(create_tasks) == 2
    assert all(
        any("hermes_agent_direct_plan[item.name].installed" in condition for condition in task["when"])
        for task in create_tasks
    )


def test_schedule_does_not_start_in_the_same_minute_as_another_enabled_job():
    mine = _minutes(DEFAULTS["hermes_agent_self_audit_cron_schedule"])
    for job in _direct_jobs():
        if job.get("enabled") is False:
            continue
        name = _render(job["name"])
        if name == DEFAULTS["hermes_agent_self_audit_cron_name"]:
            continue
        expr = _render(job["schedule"])
        if not re.match(r"^[\d*/,\- ]+$", expr) or len(expr.split()) != 5:
            continue  # non-cron-shaped schedules are stagger-test's problem
        overlap = mine & _minutes(expr)
        assert not overlap, (
            f"self-audit starts together with {name} at "
            f"{[f'{m // 60:02d}:{m % 60:02d}' for m in sorted(overlap)]}"
        )


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
