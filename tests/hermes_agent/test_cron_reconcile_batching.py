"""A converge lists installed jobs and reads markers once; an unchanged job makes no remote call."""
from __future__ import annotations

from _collection_paths import hermes_role_root

import ast
import re
from pathlib import Path

import yaml

from _role_files import include_file, role_defaults
from jinja2 import Environment

ROLE = hermes_role_root("hermes_agent")
TASKS = ROLE / "tasks"
REMOTE_MODULES = ("ansible.builtin.command", "ansible.builtin.copy", "ansible.builtin.file")
HOME = "/home/hermes/.hermes"
GITHUB_MAINT = f"{HOME}/profiles/github-maint"
SPLUNK_ADMIN = f"{HOME}/profiles/splunk-admin"
ENV = Environment()
ENV.filters["bool"] = lambda v: v if isinstance(v, bool) else str(v).lower() in ("true", "yes", "1")
ENV.filters["regex_escape"] = re.escape
ENV.filters["regex_search"] = lambda value, pattern: re.search(pattern, value)
ENV.filters["basename"] = lambda path: path.rsplit("/", 1)[-1]
# Ansible's map(attribute=..., default=...) over the dict items these tasks use.
ENV.filters["map"] = lambda items, attribute, default=None: [i.get(attribute, default) for i in items]
WANTED = yaml.safe_load(
    (ROLE / "defaults" / "main" / "30-cron-identities.yml").read_text()
)["hermes_agent_direct_job_wanted"]


def _load(name: str) -> list[dict]:
    return yaml.safe_load((TASKS / name).read_text())


def _conditions(task: dict) -> list:
    when = task.get("when", [])
    return [when] if isinstance(when, str) else list(when)


def _direct_tasks() -> list[dict]:
    """reconcile_direct_cron.yml in run order, with the withdraw include spliced in under its gate."""
    tasks: list[dict] = []
    for task in _load("reconcile_direct_cron.yml"):
        if include_file(task) == "reconcile_direct_cron_withdraw.yml":
            tasks += [{**inner, "when": _conditions(task) + _conditions(inner)}
                      for inner in _load("reconcile_direct_cron_withdraw.yml")]
        else:
            tasks.append(task)
    return tasks


def _plan_entry(name: str) -> dict:
    """One value template of the plan task's entry."""
    plan = _named(_load("reconcile_direct_cron_plan.yml"), "Direct cron | Plan every job")
    return plan["ansible.builtin.set_fact"]["hermes_agent_direct_plan_entry"][name]


def _batch() -> list[dict]:
    return _load("cron_reconcile_direct_batch.yml")[0]["block"]


def _named(tasks: list[dict], name: str) -> dict:
    return next(task for task in tasks if task.get("name") == name)


def _value(expression: str, **context):
    """Render one role expression the way Ansible does, as a Python value."""
    return ast.literal_eval(ENV.from_string(expression).render(**context))


def _wanted(job: dict, *, host: str) -> bool:
    """The role's single enablement definition. Jobs without `identities` take the default [hermes]."""
    return _value(WANTED, item=job, hermes_agent_id=host,
                  hermes_agent_job_identities=job.get("identities", ["hermes"]))


def _batch_facts(jobs: list[dict], *, host: str, existing: set[str]):
    """Run the batch's home tasks over one job table. `existing` lists the homes that exist.

    Returns (homes listed, names of jobs the fail task rejects, fail message per job).
    """
    batch = _batch()
    context = {
        "hermes_agent_hermes_home": HOME,
        "hermes_agent_direct_cron_jobs": jobs,
        "ansible_check_mode": False,
        "hermes_agent_install": {"changed": False},
    }
    declared = _value(
        _named(batch, "Direct cron | Collect every declared job home")
        ["ansible.builtin.set_fact"]["hermes_agent_direct_declared_homes"],
        **context,
    )
    # Ansible's stat omits `isdir` for a missing path, so the shape matches that.
    context["hermes_agent_direct_home_stats"] = {"results": [
        {"item": home, "stat": {"exists": True, "isdir": True} if home in existing
         else {"exists": False}}
        for home in declared
    ]}
    listed = _value(
        _named(batch, "Direct cron | Index the declared job homes that exist")
        ["ansible.builtin.set_fact"]["hermes_agent_direct_existing_homes"],
        **context,
    )
    context["hermes_agent_direct_existing_homes"] = listed
    fail = _named(batch, "Direct cron | Fail when a wanted job's profile home does not exist")
    failing, messages = [], {}
    for job in jobs:
        job_context = {**context, "item": job, "hermes_agent_direct_job_wanted": _wanted(job, host=host)}
        if all(ENV.compile_expression(cond)(**job_context) for cond in fail["when"]):
            failing.append(job["name"])
            messages[job["name"]] = ENV.from_string(fail["ansible.builtin.fail"]["msg"]).render(**job_context)
    return listed, failing, messages


def _take_list_fails(job: dict, *, host: str, lists: dict[str, str]) -> bool:
    """Whether the reconcile's 'home has no job list' fail task rejects one job."""
    task = _named(_load("reconcile_direct_cron.yml"),
                  "Direct cron | Fail when a wanted job's home has no job list")
    context = {
        "item": job,
        "ansible_check_mode": False,
        "hermes_agent_install": {"changed": False},
        "hermes_agent_hermes_home": HOME,
        "hermes_agent_direct_cron_lists": lists,
        "hermes_agent_direct_plan": {job["name"]: {"wanted": _wanted(job, host=host)}},
    }
    return all(ENV.compile_expression(str(c))(**context) for c in _conditions(task))


def _ran(
    *, wanted: bool, listed: bool | str, marker: str | None, changed: bool, name: str = "job-a"
) -> set[str]:
    """Names of the remote/CLI tasks whose `when` passes for one job.

    `installed` comes from the plan task's own exact-name match over the listing.
    """
    ctx = {
        "item": {"name": name},
        "hermes_agent_direct_wanted": wanted,
        "hermes_agent_direct_cron_list": {
            "stdout": f"Name: {listed}" if isinstance(listed, str)
            else f"Name: {name}" if listed else ""
        },
        "hermes_agent_direct_markers": {name: marker} if marker else {},
        "ansible_check_mode": False,
    }
    installed = _value(_plan_entry("installed"), **ctx)
    ctx["hermes_agent_direct_plan"] = {
        name: {"wanted": wanted, "installed": installed, "changed": changed}
    }
    ran = set()
    for task in _direct_tasks():
        if not any(m in task for m in REMOTE_MODULES):
            continue
        if all(ENV.compile_expression(str(c))(**ctx) for c in _conditions(task)):
            ran.add(task["name"].split(" {{")[0])
    return ran


def test_gated_off_job_on_a_missing_profile_home_is_neither_listed_nor_failed():
    jobs = [
        {"name": "disabled-here", "enabled": False, "hermes_home": GITHUB_MAINT},
        {"name": "owned-elsewhere", "enabled": True, "hermes_home": GITHUB_MAINT,
         "identities": ["other-agent"]},
    ]
    listed, failing, _ = _batch_facts(jobs, host="hermes-private", existing={HOME})
    assert GITHUB_MAINT not in listed
    assert failing == []
    assert not any(_take_list_fails(job, host="hermes-private", lists={HOME: ""}) for job in jobs)


def test_gated_off_job_on_an_existing_profile_home_stays_listed_so_it_can_be_withdrawn():
    job = {"name": "moved-away", "enabled": True, "hermes_home": SPLUNK_ADMIN,
           "identities": ["other-agent"]}
    listed, failing, _ = _batch_facts([job], host="hermes", existing={HOME, SPLUNK_ADMIN})
    assert SPLUNK_ADMIN in listed
    assert failing == []


def test_enabled_job_on_an_existing_profile_home_is_listed_and_reconciled():
    job = {"name": "splunk-health", "enabled": True, "hermes_home": SPLUNK_ADMIN}
    assert _wanted(job, host="hermes") is True
    listed, failing, _ = _batch_facts([job], host="hermes", existing={HOME, SPLUNK_ADMIN})
    assert SPLUNK_ADMIN in listed
    assert failing == []
    assert _take_list_fails(job, host="hermes", lists={HOME: "", SPLUNK_ADMIN: ""}) is False
    assert _ran(wanted=_wanted(job, host="hermes"), listed=False, marker=None, changed=True) == {
        "Direct cron | Create jobs",
        "Direct cron | Record desired state",
    }


ZAMMAD_REVIEW_HOME = f"{HOME}/profiles/homelab-admin"


def _zammad_review_job(*, routed: bool = True) -> dict:
    """The declared entry with its readiness gate, name, and home rendered."""
    raw = next(
        job for job in role_defaults(ROLE)["hermes_agent_direct_cron_jobs"]
        if job["name"] == "{{ hermes_agent_zammad_review_cron_name }}"
    )
    context = {
        "hermes_agent_zammad_review_cron_name": "zammad-review",
        "hermes_agent_hermes_home": HOME,
        "hermes_agent_zammad_url": "https://zammad.example.com",
        "hermes_agent_zammad_api_token": "fixture-zammad-token",
        "hermes_agent_slack_bot_token": "fixture-slack-bot-token",
        "hermes_agent_slack_app_token": "fixture-slack-app-token",
        "hermes_agent_slack_profile_deliver_targets": (
            {"homelab-admin": "slack:C0TEST"} if routed else {}
        ),
    }
    return {
        **raw,
        "name": ENV.from_string(raw["name"]).render(**context),
        "hermes_home": ENV.from_string(raw["hermes_home"]).render(**context),
        "enabled": ENV.from_string(str(raw["enabled"])).render(**context).strip() == "True",
    }


def test_zammad_review_is_reconciled_in_its_profile_home_when_ready():
    job = _zammad_review_job()
    assert job["enabled"] is True
    assert job["hermes_home"] == ZAMMAD_REVIEW_HOME
    assert _wanted(job, host="hermes") is True
    listed, failing, _ = _batch_facts([job], host="hermes", existing={HOME, ZAMMAD_REVIEW_HOME})
    assert ZAMMAD_REVIEW_HOME in listed
    assert failing == []

    assert _ran(
        name="zammad-review", wanted=True, listed=False, marker=None, changed=True
    ) == {
        "Direct cron | Create jobs",
        "Direct cron | Record desired state",
    }
