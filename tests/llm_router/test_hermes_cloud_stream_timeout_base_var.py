"""Model limits belong to homelab-contracts, not the router registry slices."""

from __future__ import annotations

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTRY_FILES = (
    REPO_ROOT / "llm-models.d/40-hermes-cloud.yml",
    REPO_ROOT / "llm-models.d/41-qwencloud-qwen.yml",
    REPO_ROOT / "llm-models.d/42-qwencloud-deepseek.yml",
    REPO_ROOT / "llm-models.d/43-qwencloud-glm.yml",
)


def _codex_subscription_entries() -> list[dict]:
    # Selected by their `subscription` flag, not by client_model_id: a
    # registered id re-typed here would trip
    # test_registry_retype_scan.py's projection-zone check, which this file
    # (tests/**/*.py) is covered by.
    matches = []
    for registry_file in REGISTRY_FILES:
        doc = yaml.safe_load(registry_file.read_text(encoding="utf-8"))
        entries = next(value for value in doc.values() if isinstance(value, list))
        matches.extend(e for e in entries if e.get("subscription") is True)
    assert matches, "expected at least one subscription-flagged entry"
    return matches


def test_registry_file_exists():
    for registry_file in REGISTRY_FILES:
        assert registry_file.is_file(), registry_file


def test_codex_subscription_timeout_is_not_duplicated_in_the_router_registry():
    for entry in _codex_subscription_entries():
        assert "stream_timeout" not in entry
        assert "request_timeout" not in entry
