"""Tracker profiles send requests with Qwen thinking disabled."""

from __future__ import annotations

from hashlib import sha256

import pytest
import yaml

from test_cron_job_provider_labels import _projection
from test_context_limits import _render, _sample_limits
from test_profile_contract import _defaults
from test_vikunja_agent_profile_config import _render_profile


TRACKER_PROFILE_NAMES = frozenset(
    {
        "tracker-reporter",
        "vikunja-pm",
        "zammad-ops",
        "youtrack-clerk",
        "youtrack-clerk-eval-medium",
        "vikunja-clerk",
        "zammad-clerk",
        "vikunja-clerk-workstation",
        "vikunja-clerk-hermes",
        "vikunja-clerk-pepper",
        "vikunja-clerk-untrusted",
        "vikunja-clerk-openhands",
        "vikunja-clerk-jobs",
        "vikunja-clerk-inbox",
        "vikunja-triage",
        "vikunja-nightly",
        "vikunja-windows",
        "vikunja-clerk-acceptance",
        "vikunja-triage-acceptance",
        "vikunja-nightly-acceptance",
        "vikunja-windows-acceptance",
    }
)
THINKING_OFF = {"chat_template_kwargs": {"enable_thinking": False}}
# Exact render of splunk-admin with shared learning defaults and the fixture job list.
# Regenerate by diffing this render against origin/develop and hashing rendered.encode().
NON_TRACKER_BASELINE_SHA256 = "b2e97671e2c178e0e93b5350ba3e0161145969204da83d0a43793d804c793447"
CRON_JOB_NAME = "vikunja-triage-sweep"
NEW_DAILY_CRON_NAMES = frozenset(
    {
        "ansible-code-repeat-changes",
        "ansible-code-slow-tasks",
        "openbao-admin-refusals",
        "assistant-nightly-inbox-groom",
        "community-daily-reflection",
        "pepper-ai-news-digest",
        "pepper-open-items-follow-up",
        "pepper-daily-summary",
        "pepper-intake-memory-tidy",
        "pepper-weekly-scouting",
        "vikunja-due-today",
        "vikunja-stale-in-progress-nudge",
        "vikunja-daily-created-closed-report",
        "zammad-ops-hourly-dedupe",
        "zammad-ops-morning-open-summary",
        "zammad-ops-midday-stale-nudge",
        "zammad-ops-evening-review",
        "zammad-ops-nightly-cleanup",
        "slack-nightly-noise-review",
        "operator-waits",
        "daily-digest-morning",
        "daily-digest-evening",
        "simplify",
    }
)


def _profiles_by_name() -> dict[str, dict]:
    return {profile["name"]: profile for profile in _defaults()["hermes_agent_profiles"]}


def _render_profile_with_cron_providers(
    profile: dict, *, exclude_job_names: frozenset[str] = frozenset()
) -> tuple[str, dict]:
    _, jobs, telemetry, _ = _projection()
    if exclude_job_names:
        names = {job["name"] for job in jobs}
        assert exclude_job_names <= names
        jobs = [job for job in jobs if job["name"] not in exclude_job_names]
        telemetry = {
            name: value
            for name, value in telemetry.items()
            if name not in exclude_job_names
        }
    rendered = _render_profile(
        profile,
        hermes_agent_direct_cron_jobs=jobs,
        hermes_agent_direct_cron_telemetry=telemetry,
    )
    return rendered, telemetry


def test_tracker_profiles_declare_thinking_false_once() -> None:
    rows = _defaults()["hermes_agent_profiles"]
    names = [profile["name"] for profile in rows]
    for name in TRACKER_PROFILE_NAMES:
        assert names.count(name) == 1
        profile = next(profile for profile in rows if profile["name"] == name)
        assert profile["thinking"] is False

    assert all(
        "thinking" not in profile
        for profile in rows
        if profile["name"] not in TRACKER_PROFILE_NAMES
    )


def test_config_templates_render_supported_reasoning_effort() -> None:
    limits = _sample_limits()
    _, gateway_config = _render("config.yaml.j2", limits)
    assert gateway_config["agent"]["reasoning_effort"] == "high"

    profiles = _profiles_by_name()
    thinking_profile = dict(profiles["splunk-admin"], thinking=True)
    _, thinking_config = _render(
        "config-profile.yaml.j2", limits, hermes_agent_profile=thinking_profile
    )
    assert thinking_config["agent"]["reasoning_effort"] == "high"

    _, no_thinking_config = _render(
        "config-profile.yaml.j2",
        limits,
        hermes_agent_profile=profiles["tracker-reporter"],
    )
    assert no_thinking_config["agent"]["reasoning_effort"] == "none"


@pytest.mark.parametrize("profile_name", sorted(TRACKER_PROFILE_NAMES))
def test_tracker_profile_requests_disable_thinking_in_every_provider(profile_name: str) -> None:
    profile = _profiles_by_name()[profile_name]
    rendered, telemetry = _render_profile_with_cron_providers(profile)
    config = yaml.safe_load(rendered)
    providers = {provider["name"]: provider for provider in config["custom_providers"]}

    assert config["agent"]["reasoning_effort"] == "none"
    assert providers["hermes-shared"]["extra_body"] == THINKING_OFF

    cron_provider_name = telemetry[CRON_JOB_NAME]["provider"]
    assert providers[cron_provider_name]["extra_body"] == {
        "metadata": {"hermes_job": CRON_JOB_NAME},
        **THINKING_OFF,
    }


def test_non_tracker_profile_render_matches_shared_learning_baseline() -> None:
    profile = _profiles_by_name()["splunk-admin"]
    assert "thinking" not in profile
# The daily cron rows add provider entries; exclude them so the pinned render covers the rest.
    rendered, telemetry = _render_profile_with_cron_providers(
        profile, exclude_job_names=NEW_DAILY_CRON_NAMES
    )
    config = yaml.safe_load(rendered)
    providers = {provider["name"]: provider for provider in config["custom_providers"]}

    assert config["agent"]["reasoning_effort"] == "high"
    assert "extra_body" not in providers["hermes-shared"]
    cron_provider_name = telemetry[CRON_JOB_NAME]["provider"]
    assert providers[cron_provider_name]["extra_body"] == {
        "metadata": {"hermes_job": CRON_JOB_NAME}
    }
    assert sha256(rendered.encode()).hexdigest() == NON_TRACKER_BASELINE_SHA256
