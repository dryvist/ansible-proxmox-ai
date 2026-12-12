from __future__ import annotations

from _collection_paths import hermes_role_root

import re
from pathlib import Path

from jinja2 import Environment
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_TASKS = hermes_role_root("hermes_agent") / 'tasks'

SCHEDULER_TASKS = {
    "Route a self-declared cron failure through _cron_route",
    "Deliver a self-declared cron failure through the failure lane",
    "Route unresolved_origin through the failure lane for a declared failure",
}
LEDGER_TASK = "Route the run-ledger classification through the failure lane for a declared failure"


def _load_tasks() -> list[dict]:
    return yaml.safe_load((ROLE_TASKS / "patches_cron_failure_routing.yml").read_text())


def _task(tasks: list[dict], name: str) -> dict:
    return next(task for task in tasks if task.get("name") == name)


def test_cron_failure_routing_preflights_all_anchors_before_replacing() -> None:
    patch_tasks = _load_tasks()
    names = [task.get("name") for task in patch_tasks]
    guard = names.index(
        "Validate every cron failure-routing patch anchor before changing source"
    )
    first_replace = names.index(
        "Route a self-declared cron failure through _cron_route"
    )
    assert guard < first_replace

    conditions = patch_tasks[guard]["ansible.builtin.assert"]["that"]
    assert len(conditions) == 2
    assert all("hermes_agent_cron_failure_routing_source_text" in c for c in conditions)
    assert conditions[0].count(" is not none") == 4
    assert " or (" in conditions[0]
    assert "d.declared_failure = _cron_declared_failure" in conditions[0]
    assert "def _cron_route(" in conditions[1]
    assert "hermes_agent_cron_failure_bookkeeping_source_text" in conditions[0]

    first_regexp = patch_tasks[first_replace]["ansible.builtin.replace"]["regexp"]
    assert (
        "output_file=output_file, agent_declared=d\\.agent_declared\\)$"
        in first_regexp
    )
    assert (
        "(?!\\n[ \\t]*job, deliver_content, _cron_declared)"
        in first_regexp
    )
    replacement = patch_tasks[first_replace]["ansible.builtin.replace"]["replace"]
    source = (
        "    (\n"
        "        deliver_content, d.blocked_config, _silent_alert, d.incident_acked, "
        "d.failure_incident_id,\n"
        "    ) = _compose_run_delivery(\n"
        "        job, success=d.success, error=d.error, final_response=final_response,\n"
        "        output_file=output_file, agent_declared=d.agent_declared)\n"
    )
    patched, count = re.subn(
        first_regexp,
        replacement,
        source,
        flags=re.MULTILINE,
    )
    assert count == 1
    _, count = re.subn(first_regexp, replacement, patched, flags=re.MULTILINE)
    assert count == 0
