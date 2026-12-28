"""Local serving roles keep prompt prefix caching on and refuse to converge without it."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _load(path: str):
    return yaml.safe_load((ROOT / path).read_text())


def _assert_task(path: str, name: str) -> dict:
    task = next(t for t in _load(path) if t.get("name") == name)
    return task["ansible.builtin.assert"]


def test_vllm_prefix_caching_default_is_on_and_asserted() -> None:
    defaults = _load("roles/llm_gpu_serving/defaults/main/00-core.yml")
    assert defaults["llm_gpu_serving_vllm_prefix_caching_enabled"] is True
    check = _assert_task("roles/llm_gpu_serving/tasks/validate-profiles.yml", "Assert vLLM prefix caching is on")
    assert check["that"] == ["llm_gpu_serving_vllm_prefix_caching_enabled | bool"]
