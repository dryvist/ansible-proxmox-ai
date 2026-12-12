"""Converge-time Kanban unblock: native CLI, guarded to cards blocked right now."""

from __future__ import annotations

import json

import yaml
from jinja2 import Environment

from conftest import ROLE_ROOT
from _role_files import role_defaults

TASKS = yaml.safe_load((ROLE_ROOT / "tasks" / "kanban_unblock.yml").read_text())


def _env() -> Environment:
    env = Environment()
    env.filters["from_json"] = json.loads
    env.filters["intersect"] = lambda a, b: [x for x in a if x in b]
    return env


def _select(requested: list[str], board: list[dict]) -> list[str]:
    expr = TASKS[1]["ansible.builtin.set_fact"]["hermes_agent_kanban_unblock_ids"]
    rendered = _env().from_string(expr).render(
        hermes_agent_kanban_unblock=requested,
        hermes_agent_kanban_blocked_raw={"stdout": json.dumps(board)},
    )
    return yaml.safe_load(rendered.strip())


def test_read_is_side_effect_free_and_unblock_runs_as_hermes_only_when_needed() -> None:
    read, _, unblock = TASKS
    expression = read["ansible.builtin.command"]["argv"].strip()[2:-2]
    argv = _env().compile_expression(expression)(
        hermes_agent_bin="/usr/local/bin/hermes",
        hermes_agent_cli_profile_args=["--profile", "default"],
    )
    assert argv == [
        "/usr/local/bin/hermes", "--profile", "default", "kanban", "list",
        "--status", "blocked", "--json",
    ]
    assert read["changed_when"] is False
    assert "'kanban', 'unblock'" in unblock["ansible.builtin.command"]["argv"]
    assert unblock["become_user"] == "{{ hermes_agent_user }}"
    assert unblock["when"] == "hermes_agent_kanban_unblock_ids | length > 0"
