from __future__ import annotations

import re
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
RESTART_TASKS = REPO_ROOT / "playbooks/tasks/llm_router_rolling_restart.yml"
PENDING_TASKS = REPO_ROOT / "roles/llm_router/tasks/mark-restart-pending.yml"
ROUTER_ROLLING_PLAYBOOK = REPO_ROOT / "playbooks/llm-serving.yml"


def test_rolling_restart_detects_config_written_after_active_unit_start() -> None:
    tasks = yaml.safe_load(PENDING_TASKS.read_text(encoding="utf-8"))
    steps = {task["name"]: task for task in tasks}

    service = steps["Read LiteLLM service state before checking its rendered config"]
    assert service["ansible.builtin.systemd_service"] == {"name": "{{ llm_router_service }}"}
    assert service["register"] == "llm_router_rolling_service"

    config = steps["Read rendered router config timestamp"]
    assert config["ansible.builtin.stat"] == {"path": "{{ llm_router_config_file }}"}
    assert config["register"] == "llm_router_rolling_config"

    config_mtime = steps["Format rendered router config timestamp in the member timezone"]
    assert config_mtime["ansible.builtin.command"]["argv"] == [
        "date",
        "--date=@{{ llm_router_rolling_config.stat.mtime }}",
        "+%Y-%m-%d %H:%M:%S.%6N",
    ]
    assert config_mtime["changed_when"] is False
    assert config_mtime["check_mode"] is False

    pending = steps["Mark active routers with newer config pending"]
    pending_expression = pending["ansible.builtin.set_fact"]["llm_router_restart_pending"]
    assert "llm_router_restart_pending | default(false) | bool" in pending_expression
    assert "status.ActiveState" in pending_expression
    assert "status.ActiveEnterTimestamp" in pending_expression
    assert "to_datetime('%a %Y-%m-%d %H:%M:%S')" in pending_expression
    assert "to_datetime('%Y-%m-%d %H:%M:%S.%f')" in pending_expression
    assert "<" in pending_expression

    helper = yaml.safe_load(RESTART_TASKS.read_text(encoding="utf-8"))
    block = next(
        task
        for task in helper
        if task.get("name") == "Restart pending members and verify every member"
    )
    helper_steps = {task["name"]: task for task in block["block"]}

    mark_pending = helper_steps[
        "Mark the member pending when its running unit predates its rendered config"
    ]
    assert mark_pending["ansible.builtin.include_role"] == {
        "name": "llm_router",
        "tasks_from": "mark-restart-pending.yml",
    }
    assert block["block"].index(mark_pending) < block["block"].index(
        helper_steps["Restart litellm"]
    )

    restart = helper_steps["Restart litellm"]
    assert restart["when"] == "llm_router_restart_pending | default(false) | bool"


def test_rolling_restart_helper_uses_only_in_scope_router_vars() -> None:
    helper = yaml.safe_load(RESTART_TASKS.read_text(encoding="utf-8"))
    block = next(
        task
        for task in helper
        if task.get("name") == "Restart pending members and verify every member"
    )

    referenced_tasks = [
        task
        for section in ("block", "rescue", "always")
        for task in block.get(section, [])
        if "ansible.builtin.include_role" not in task
    ]
    references = {
        identifier
        for task in referenced_tasks
        for identifier in re.findall(
            r"\bllm_router_[a-z0-9_]+\b", yaml.safe_dump(task)
        )
    }

    def nested_tasks(tasks: list[dict]) -> list[dict]:
        result = []
        for task in tasks:
            result.append(task)
            for section in ("block", "rescue", "always"):
                result.extend(nested_tasks(task.get(section, [])))
        return result

    defined = set()
    for task in nested_tasks(helper):
        if "register" in task:
            defined.add(task["register"])
        defined.update(task.get("ansible.builtin.set_fact", {}))

    playbook = yaml.safe_load(ROUTER_ROLLING_PLAYBOOK.read_text(encoding="utf-8"))
    rolling_play = next(
        play
        for play in playbook
        if any(
            task.get("ansible.builtin.import_tasks")
            == "tasks/llm_router_rolling_restart.yml"
            for task in play.get("tasks", [])
        )
    )
    vars_defined = set()
    playbooks_dir = REPO_ROOT / "playbooks"
    for vars_file in rolling_play.get("vars_files", []):
        path = vars_file.replace("{{ playbook_dir }}", str(playbooks_dir))
        values = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
        if isinstance(values, dict):
            vars_defined.update(values)

    remaining = references - defined - vars_defined
    assert not remaining, f"out-of-scope router variables: {sorted(remaining)}"
