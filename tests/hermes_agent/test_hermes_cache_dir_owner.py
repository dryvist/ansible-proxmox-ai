"""The Hermes model-catalog cache directory is claimed after runtime setup.

The cache is a child of HERMES_HOME. The role creates HERMES_HOME and claims
the log and backup directories before it claims the cache directory.

Runs bare (`python3 tests/hermes_agent/test_hermes_cache_dir_owner.py`) or under
pytest.
"""
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
TASK_FILE = REPO_ROOT / "roles" / "hermes_agent" / "tasks" / "venv_extras_and_users.yml"
HOME_TASK = "Ensure HERMES_HOME exists"
CACHE_TASK = "Ensure the Hermes cache directory is owned by the runtime user"
RUNTIME_DIR_TASKS = (
    "Ensure the Hermes log directory is owned by the runtime user",
    "Ensure the Hermes backups directory is owned by the runtime user",
)


def _tasks():
    return yaml.safe_load(TASK_FILE.read_text(encoding="utf-8"))


def _named(name):
    matches = [task for task in _tasks() if task.get("name") == name]
    assert len(matches) == 1, f"expected one task named {name!r}, found {len(matches)}"
    return matches[0]


def test_cache_task_targets_the_cache_child_of_hermes_home():
    args = _named(CACHE_TASK)["ansible.builtin.file"]

    assert args["path"] == "{{ hermes_agent_hermes_home }}/cache"


def test_cache_task_is_a_directory_owned_by_the_runtime_user():
    args = _named(CACHE_TASK)["ansible.builtin.file"]

    assert args["state"] == "directory"
    assert args["owner"] == "{{ hermes_agent_user }}"
    assert args["group"] == "{{ hermes_agent_user }}"
    assert args["mode"] == "0700"


def test_cache_task_runs_after_home_and_runtime_directory_tasks():
    names = [task.get("name") for task in _tasks()]
    home_index = names.index(HOME_TASK)
    cache_index = names.index(CACHE_TASK)

    assert cache_index > home_index
    assert all(home_index < names.index(name) < cache_index for name in RUNTIME_DIR_TASKS)


if __name__ == "__main__":
    for test in (
        test_cache_task_targets_the_cache_child_of_hermes_home,
        test_cache_task_is_a_directory_owned_by_the_runtime_user,
        test_cache_task_runs_after_home_and_runtime_directory_tasks,
    ):
        test()
        print(f"PASS {test.__name__}")
