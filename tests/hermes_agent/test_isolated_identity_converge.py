"""Isolated identities keep their UI, cron delivery, and writable paths scoped."""

from conftest import ROLE_ROOT
from _role_files import role_defaults, role_tasks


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
