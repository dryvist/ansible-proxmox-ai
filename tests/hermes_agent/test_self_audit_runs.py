from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml
from jinja2 import Environment

from _role_files import direct_plan_var


ROOT = Path(__file__).resolve().parents[2]
ROLE = ROOT / "roles" / "hermes_agent"
ROLE_DEFAULTS = ROOT / "roles" / "hermes_agent" / "defaults" / "main"
RUNS_FILE = ROLE_DEFAULTS / "145-self-audit.yml"
AGGREGATION_FILE = ROLE_DEFAULTS / "43-direct-cron-jobs-core.yml"
EXPECTED = {
    "self-audit": ("41 6 * * *", "hermes-self-audit.md"),
    "operator-waits": ("53 6 * * *", "hermes-assistant-nudge.md"),
    "simplify": ("23 3 * * *", "hermes-curriculum-improve.md"),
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


def _render(value: object, **overrides: object) -> object:
    env = Environment(autoescape=False)
    env.filters["bool"] = bool
    rendered = env.from_string(str(value)).render(**{**_runs_defaults(), **overrides})
    return yaml.safe_load(rendered)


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

    assert jobs["self-audit"]["enabled_toolsets"] == "{{ hermes_agent_cron_toolsets }}"
    assert _render(
        jobs["operator-waits"]["enabled_toolsets"],
        hermes_agent_vikunja_mcp_available=True,
    ) == ["memory", "session_search", "mcp-vikunja"]
    assert _render(
        jobs["operator-waits"]["enabled_toolsets"],
        hermes_agent_vikunja_mcp_available=False,
    ) == ["memory", "session_search"]
    assert _render(
        jobs["simplify"]["enabled_toolsets"],
        hermes_agent_vikunja_mcp_available=True,
    ) == ["memory", "skills", "file", "todo", "mcp-vikunja"]
    assert _render(
        jobs["simplify"]["enabled_toolsets"],
        hermes_agent_vikunja_mcp_available=False,
    ) == ["memory", "skills", "file", "todo"]


def test_fixed_layout_runs_skip_the_generic_cron_footer() -> None:
    jobs = _jobs()
    assert all(jobs[name]["append_generic_footer"] is False for name in EXPECTED)

    expression = direct_plan_var(ROLE, "hermes_agent_direct_prompt_text")
    env = Environment(autoescape=False)
    env.filters["bool"] = bool
    env.filters["regex_replace"] = lambda value, pattern, replacement="": re.sub(
        pattern, replacement, value
    )
    env.globals["lookup"] = lambda source, name, **kwargs: (
        "FIXED PROMPT" if source == "vars" else "GENERIC FOOTER"
    )
    render = env.from_string(expression)

    for name in EXPECTED:
        prompt = render.render(
            item={**jobs[name], "prompt_var": "fixture_prompt"},
            hermes_agent_direct_deliver="slack:C-STATUS",
            hermes_agent_prompts_path="/prompts",
        )
        assert prompt == "FIXED PROMPT"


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
