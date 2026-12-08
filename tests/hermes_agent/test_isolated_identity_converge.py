"""Isolated identities keep their UI, cron delivery, and writable paths scoped."""

import yaml
from jinja2 import Environment

from conftest import ROLE_ROOT
from _role_files import role_defaults, role_tasks


def test_webui_default_follows_isolation_posture() -> None:
    defaults = role_defaults(ROLE_ROOT)
    environment = Environment(autoescape=False)
    environment.filters["bool"] = bool

    for overrides, expected in (
        ({"hermes_agent_isolated": True}, False),
        ({"hermes_agent_isolated": False}, True),
        ({}, True),
    ):
        context = {**defaults, **overrides}
        context["hermes_agent_is_isolated"] = yaml.safe_load(
            environment.from_string(defaults["hermes_agent_is_isolated"]).render(
                **context
            )
        )
        rendered = environment.from_string(
            defaults["hermes_agent_webui_enabled"]
        ).render(**context)
        assert yaml.safe_load(rendered) is expected, overrides


def test_pepper_home_jobs_and_ai_news_keep_distinct_delivery() -> None:
    defaults = role_defaults(ROLE_ROOT)
    environment = Environment(autoescape=False)
    jobs = {
        environment.from_string(job["name"]).render(**defaults): job
        for job in defaults["hermes_agent_direct_cron_jobs"]
    }

    for name in (
        "pepper-open-items-follow-up",
        "pepper-daily-summary",
        "pepper-intake-memory-tidy",
        "pepper-release-watch",
    ):
        assert jobs[name]["deliver"] == "slack:{{ hermes_agent_slack_home_channel }}", name
        assert "hermes_agent_slack_home_channel | length > 0" in jobs[name]["enabled"], name

    for name in ("pepper-ai-news-digest", "ai-news-hourly"):
        assert "hermes_agent_slack_home_channel" not in jobs[name]["deliver"], name


def test_writable_runtime_directories_are_owned_recursively() -> None:
    file_tasks = [
        task["ansible.builtin.file"]
        for task in role_tasks(ROLE_ROOT)
        if "ansible.builtin.file" in task
    ]

    for path in (
        "{{ hermes_agent_log_directory }}",
        "{{ hermes_agent_hermes_home }}/backups",
    ):
        matches = [task for task in file_tasks if task.get("path") == path]
        assert matches, path
        for task in matches:
            assert task["state"] == "directory", path
            assert task["owner"] == "{{ hermes_agent_user }}", path
            assert task["group"] == "{{ hermes_agent_user }}", path
            assert "mode" not in task, path  # a recursive mode would also apply to the log files
            assert task["recurse"] is True, path
