from __future__ import annotations

from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
PENDING_TASKS = REPO_ROOT / "roles/llm_router/tasks/mark-restart-pending.yml"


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
