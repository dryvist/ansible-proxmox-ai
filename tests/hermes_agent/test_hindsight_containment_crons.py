"""Splunk health and the self-audit run while the Hindsight service is off."""

from __future__ import annotations

from pathlib import Path

import jinja2
import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULTS = REPO_ROOT / "roles/hermes_agent/defaults/main"
ENV = jinja2.Environment()
ENV.filters["bool"] = lambda value: str(value).lower() in {"true", "1", "yes", "on"}


def _enabled(expression: str, service_enabled: bool) -> bool:
    context = {
        "hindsight_service_enabled": service_enabled,
        "hermes_agent_splunk_health_enabled": True,
        "hermes_agent_self_audit_enabled": True,
        "hermes_agent_self_audit_cron_enabled": True,
        "hermes_agent_splunk_monitor_enabled": True,
        "hermes_agent_splunk_mcp_url": "https://mcp.example.test/splunk",
        "hermes_agent_slack_bot_token": "set",
        "hermes_agent_slack_app_token": "set",
        "hermes_agent_slack_home_channel": "set",
        "hermes_agent_slack_issues_channel": "set",
        "hermes_agent_slack_profile_deliver_targets": {"splunk-admin": "slack:profile-channel"},
    }
    return yaml.safe_load(ENV.from_string(expression).render(**context))


def test_splunk_health_and_self_audit_run_without_hindsight() -> None:
    service = yaml.safe_load((DEFAULTS / "48-splunk-health.yml").read_text())
    self_audit = yaml.safe_load((DEFAULTS / "145-self-audit.yml").read_text())
    for job in (service["hermes_agent_direct_cron_jobs_splunk_health"][0],
                self_audit["hermes_agent_direct_cron_jobs_self_audit"][0]):
        assert _enabled(job["enabled"], False)
        assert _enabled(job["enabled"], True)


def test_direct_cron_disabled_state_withdraws_installed_job() -> None:
    tasks = REPO_ROOT / "roles/hermes_agent/tasks"
    reconcile = (tasks / "reconcile_direct_cron.yml").read_text()
    reconcile += (tasks / "reconcile_direct_cron_withdraw.yml").read_text()
    assert "Remove job not owned by this agent: {{ item.name }}" in reconcile
    assert "not (hermes_agent_direct_wanted | bool)" in reconcile
