"""Isolated identities keep their UI, cron delivery, and writable paths scoped."""

import yaml

from conftest import ROLE_ROOT
from _role_files import role_defaults, role_tasks


COMPANION_UI_BLOCKS = {
    "Install and run hermes-webui": "hermes_agent_webui_enabled",
    "Install and run hermes-studio": "hermes_agent_studio_enabled",
}
GUEST_ENVIRONMENT = "{{ hermes_agent_guest_environment }}"


def test_companion_uis_default_on_regardless_of_isolation() -> None:
    defaults = role_defaults(ROLE_ROOT)

    for flag in COMPANION_UI_BLOCKS.values():
        assert defaults[flag] is True, flag


def test_webui_unit_loads_the_proxy_file_only_on_an_isolated_guest() -> None:
    """bootstrap.py resolves dependencies at start, so the unit needs the proxy too."""
    template = (ROLE_ROOT / "templates" / "hermes-webui.service.j2").read_text()

    assert (
        "{% if hermes_agent_is_isolated | bool %}\n"
        "EnvironmentFile={{ hermes_agent_proxy_environment_file }}\n"
        "{% endif %}"
    ) in template


def test_companion_ui_network_steps_use_the_guest_environment() -> None:
    """Every companion UI download reaches upstream through the guest egress proxy."""
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "companion_uis.yml").read_text())
    blocks = {task["name"]: task for task in tasks if task.get("name") in COMPANION_UI_BLOCKS}

    assert set(blocks) == set(COMPANION_UI_BLOCKS)
    for name, block in blocks.items():
        assert block.get("environment") == GUEST_ENVIRONMENT, name
        for task in block["block"]:
            # A task-level environment replaces the block's, so it must carry the guest one too.
            if "environment" in task:
                assert "hermes_agent_guest_environment" in str(task["environment"]), task["name"]


def test_companion_ui_git_tasks_use_a_full_fetch() -> None:
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "companion_uis.yml").read_text())

    def git_modules(items):
        for task in items or []:
            if "ansible.builtin.git" in task:
                yield task["ansible.builtin.git"]
            for section in ("block", "rescue", "always"):
                yield from git_modules(task.get(section, []))

    git_tasks = list(git_modules(tasks))
    assert git_tasks
    # A shallow fetch into a detached tag checkout fails in the git module.
    assert all("depth" not in task for task in git_tasks)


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
