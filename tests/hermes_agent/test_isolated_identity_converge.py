"""Isolated identities keep their UI, cron delivery, and writable paths scoped."""

import pytest
import yaml
from jinja2 import Environment

from conftest import ROLE_ROOT
from _role_files import role_defaults, role_tasks


@pytest.mark.parametrize(
    "flag", ["hermes_agent_webui_enabled", "hermes_agent_studio_enabled"]
)
def test_companion_ui_default_follows_isolation_posture(flag: str) -> None:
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
            defaults[flag]
        ).render(**context)
        assert yaml.safe_load(rendered) is expected, overrides


def test_no_pepper_scheduled_job_delivers_to_the_home_channel() -> None:
    """The main-channel rule keeps scheduled output out of the home channel."""
    defaults = role_defaults(ROLE_ROOT)
    pepper_jobs = [
        job for job in defaults["hermes_agent_direct_cron_jobs"]
        if "pepper" in (job.get("identities") or [])
    ]

    assert pepper_jobs
    for job in pepper_jobs:
        assert "hermes_agent_slack_home_channel" not in str(job.get("deliver", "")), job["name"]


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
