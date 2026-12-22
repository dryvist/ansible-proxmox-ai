"""The lane-walk probe key reaches every lane except through local deployments."""

from __future__ import annotations

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
TARGET_KEYS = REPO_ROOT / "roles/llm_router/defaults/main/56a-target-keys.yml"


def test_probe_key_excludes_local_and_uses_lane_projection():
    keys = yaml.safe_load(TARGET_KEYS.read_text())["_llm_router_target_virtual_keys"]
    key = next(item for item in keys if item["alias"] == "lane-walk-probe")
    assert "!local" in key["tags"]
    assert "&local" not in key["tags"]
    assert key["daily_budget"] == "{{ _llm_router_key_daily_budget }}"
    assert key["models"] == "{{ llm_router_lane_names }}"
