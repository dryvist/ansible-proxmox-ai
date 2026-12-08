from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from jinja2 import Environment


ROOT = Path(__file__).resolve().parents[2]
ROLE_DEFAULTS = ROOT / "roles" / "hermes_agent" / "defaults" / "main"
RUNS_FILE = ROLE_DEFAULTS / "145-self-audit.yml"
AGGREGATION_FILE = ROLE_DEFAULTS / "43-direct-cron-jobs-core.yml"
EXPECTED = {
    "self-audit": ("41 6 * * *", "hermes-self-audit.md"),
    "operator-waits": ("53 6 * * *", "hermes-operator-waits.md"),
    "simplify": ("23 3 * * *", "hermes-nightly-simplify.md"),
}
AGENTS = [
    pytest.param(
        {
            "hermes_agent_id": "pepper",
            "hermes_agent_identity": "pepper",
            "hermes_agent_isolated": True,
        },
        id="pepper-isolated-agent",
    ),
    pytest.param(
        {
            "hermes_agent_id": "hermes",
            "hermes_agent_identity": "hermes",
            "hermes_agent_isolated": False,
        },
        id="main-guest-profile",
    ),
]


def _runs_defaults() -> dict:
    return yaml.safe_load(RUNS_FILE.read_text())


def _render(value: object, **overrides: object) -> str:
    env = Environment(autoescape=False)
    env.filters["bool"] = bool
    return env.from_string(str(value)).render(**{**_runs_defaults(), **overrides})


def _jobs() -> dict[str, dict]:
    runs = _runs_defaults()["hermes_agent_direct_cron_jobs_self_audit"]
    return {_render(job["name"]): job for job in runs}


def _enabled(job: dict, identity: dict, *, status_channel: str, shared_default: bool) -> bool:
    defaults = _runs_defaults()
    context = {
        **defaults,
        **identity,
        "hermes_agent_self_audit_enabled": shared_default,
        "hermes_agent_slack_status_channel": status_channel,
        "hermes_agent_slack_bot_token": "fixture-bot-token",
        "hermes_agent_slack_app_token": "fixture-app-token",
    }
    env = Environment(autoescape=False)
    env.filters["bool"] = bool
    status = env.from_string(
        str(defaults["hermes_agent_self_audit_cron_enabled"])
    ).render(**context)
    context["hermes_agent_self_audit_cron_enabled"] = yaml.safe_load(status)
    return yaml.safe_load(env.from_string(str(job["enabled"])).render(**context))


@pytest.mark.parametrize("identity", AGENTS)
def test_shared_audit_runs_are_declared_for_each_hermes_agent(identity: dict) -> None:
    jobs = _jobs()

    assert set(jobs) == set(EXPECTED)
    for name, (schedule, prompt_file) in EXPECTED.items():
        job = jobs[name]
        assert _render(job["schedule"]) == schedule
        assert _render(job["prompt_file"]) == prompt_file
        assert job["deliver"] == "slack:{{ hermes_agent_slack_status_channel }}"
        assert _render(
            job["deliver"], hermes_agent_slack_status_channel="C-STATUS"
        ) == "slack:C-STATUS"
        assert "hermes_agent_slack_hermes_all_channel" not in job["deliver"]
        assert "hermes_agent_slack_home_channel" not in job["deliver"]
        assert "identities" not in job
        assert "hermes_home" not in job

    aggregate = yaml.safe_load(AGGREGATION_FILE.read_text())[
        "hermes_agent_direct_cron_jobs"
    ]
    assert "hermes_agent_direct_cron_jobs_self_audit" in aggregate
    assert all(
        _enabled(jobs[name], identity, status_channel="C-STATUS", shared_default=True)
        for name in EXPECTED
    )


@pytest.mark.parametrize("identity", AGENTS)
def test_audit_runs_use_only_their_requested_toolsets(identity: dict) -> None:
    jobs = _jobs()

    assert jobs["self-audit"]["enabled_toolsets"] == "{{ hermes_agent_slack_toolsets }}"
    assert jobs["operator-waits"]["enabled_toolsets"] == [
        "memory",
        "session_search",
        "mcp-vikunja",
    ]
    assert jobs["simplify"]["enabled_toolsets"] == [
        "memory",
        "skills",
        "file",
        "todo",
        "mcp-vikunja",
    ]


@pytest.mark.parametrize("identity", AGENTS)
def test_audit_runs_are_disabled_without_status_channel_or_shared_override(
    identity: dict,
) -> None:
    jobs = _jobs()

    assert all(
        not _enabled(jobs[name], identity, status_channel="", shared_default=True)
        for name in EXPECTED
    )
    assert all(
        not _enabled(jobs[name], identity, status_channel="C-STATUS", shared_default=False)
        for name in EXPECTED
    )
