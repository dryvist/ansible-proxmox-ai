from __future__ import annotations

from _collection_paths import hermes_role_root

import hashlib
import json
import re
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
TASK_ROOT = hermes_role_root("hermes_agent") / 'tasks'
CHECKSUM_KEYS = (
    "schedule",
    "prompt",
    "skills",
    "script",
    "deliver",
    "failure_deliver",
    "workdir",
    "model",
    "provider",
    "base_url",
    "enabled_toolsets",
    "no_agent",
)
RUNTIME_REWRITTEN_KEYS = (
    "last_run_at",
    "last_status",
    "last_error",
    "last_delivery_error",
    "last_delivery_unverified",
    "last_failure",
    "failure_streak",
    "repeat",
    "next_run_at",
    "state",
    "enabled",
    "paused_at",
    "paused_reason",
    "latest_execution",
    "live_execution",
    "created_at",
    "schedule_display",
    "origin",
)


def _tasks(path: Path) -> list[dict]:
    return yaml.safe_load(path.read_text()) or []


def _task(tasks: list[dict], name: str) -> dict:
    return next(task for task in tasks if task.get("name") == name)


def _row_checksum(row: dict) -> str:
    payload = {key: row.get(key) for key in CHECKSUM_KEYS}
    encoded = json.dumps(payload, sort_keys=True).encode()
    return hashlib.sha256(encoded).hexdigest()


def _drift(recorded: list[dict], installed: list[dict]) -> list[dict]:
    drift = []
    for entry in recorded:
        row = next(
            (
                candidate
                for candidate in installed
                if candidate.get("store") == entry["store"]
                and candidate.get("name") == entry["name"]
            ),
            None,
        )
        identity = {"store": entry["store"], "name": entry["name"]}
        if row is None:
            drift.append(identity)
        elif row.get("enabled", True) and _row_checksum(row) != entry["sha256"]:
            drift.append(identity)
    return drift


def test_checksum_contains_only_the_twelve_stable_installed_row_keys() -> None:
    rows = _tasks(TASK_ROOT / "cron_source_guard_rows.yml")
    task = _task(rows, "Direct cron | Build checksummed installed rows")
    expression = task["ansible.builtin.set_fact"]["hermes_agent_source_guard_rows"]
    match = re.search(r"'sha256':\s*\(\{(.*?)\}\s*\|\s*to_json", expression, re.DOTALL)
    assert match
    payload = match.group(1)
    pairs = re.findall(r"'([a-z_]+)': row\.get\('([a-z_]+)'\)", payload)
    assert [key for key, _ in pairs] == list(CHECKSUM_KEYS)
    assert all(key == value for key, value in pairs)
    # Quoted, so `enabled` does not match inside `enabled_toolsets`.
    assert all(f"'{key}'" not in payload for key in RUNTIME_REWRITTEN_KEYS)
