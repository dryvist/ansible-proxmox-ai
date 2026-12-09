"""Hindsight retain uses its dedicated primary-route alias, with request
limits and retries justified by live observations.
"""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from _group_vars import load_group_vars_all
from _compose_render import env_line, render

REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATE_PATH = REPO_ROOT / "roles/hindsight_docker/templates/docker-compose.yml.j2"
LIVE_FIXTURE = REPO_ROOT / "tests/hindsight_docker/fixtures/live-retain-observations.json"


def test_retain_scope_uses_the_dedicated_primary_route_alias() -> None:
    rendered = render()
    inventory = load_group_vars_all()
    selected_model = inventory["hindsight_retain_model"]
    assert f'"{selected_model}"' in env_line(rendered, "HINDSIGHT_API_RETAIN_LLM_MODEL")
    assert f'"{selected_model}"' in env_line(rendered, "HINDSIGHT_API_LLM_MODEL")


def test_retain_scope_limits_each_process_to_one_in_flight_extraction() -> None:
    rendered = render()
    assert '"1"' in env_line(rendered, "HINDSIGHT_API_RETAIN_LLM_MAX_CONCURRENT")


def test_background_llm_timeouts_accept_the_tier_2_wait_and_execution_budget() -> None:
    rendered = render({
        "hindsight_docker_retain_llm_timeout": 45000,
        "hindsight_docker_consolidation_llm_timeout": 45000,
    })
    for name in ("RETAIN", "CONSOLIDATION"):
        assert '"45000"' in env_line(rendered, f"HINDSIGHT_API_{name}_LLM_TIMEOUT")


def test_retain_limits_cover_real_target_observations() -> None:
    observed = json.loads(LIVE_FIXTURE.read_text())
    replicas = observed["replicas"]
    rendered = render()

    output_cap = int(
        env_line(rendered, "HINDSIGHT_API_RETAIN_MAX_COMPLETION_TOKENS").split(":", 1)[1]
        .strip()
        .strip('"')
    )
    request_timeout = int(
        env_line(rendered, "HINDSIGHT_API_RETAIN_LLM_TIMEOUT").split(":", 1)[1]
        .strip()
        .strip('"')
    )
    provider_retries = int(
        env_line(rendered, "HINDSIGHT_API_RETAIN_LLM_MAX_RETRIES").split(":", 1)[1]
        .strip()
        .strip('"')
    )
    initial_backoff = float(
        env_line(rendered, "HINDSIGHT_API_RETAIN_LLM_INITIAL_BACKOFF").split(":", 1)[1]
        .strip()
        .strip('"')
    )
    max_backoff = float(
        env_line(rendered, "HINDSIGHT_API_RETAIN_LLM_MAX_BACKOFF").split(":", 1)[1]
        .strip()
        .strip('"')
    )
    wall_timeout = int(
        env_line(rendered, "HINDSIGHT_API_RETAIN_WALL_TIMEOUT").split(":", 1)[1]
        .strip()
        .strip('"')
    )
    worker_retries = int(
        env_line(rendered, "HINDSIGHT_API_WORKER_MAX_RETRIES").split(":", 1)[1]
        .strip()
        .strip('"')
    )
    worker_backoff = int(
        env_line(rendered, "HINDSIGHT_API_WORKER_TASK_RETRY_BACKOFF_SECONDS").split(":", 1)[1]
        .strip()
        .strip('"')
    )

    assert output_cap >= max(replica["output_tokens_p99"] for replica in replicas)
    assert request_timeout > max(replica["llm_latency_p99_seconds"] for replica in replicas)
    provider_retry_budget = sum(
        min(initial_backoff * (2**attempt), max_backoff) * 1.2
        for attempt in range(provider_retries)
    )
    task_attempt_budget = (provider_retries + 1) * request_timeout + provider_retry_budget
    assert worker_retries > 0 and worker_backoff > 0
    assert wall_timeout >= task_attempt_budget

    key_file = REPO_ROOT / "roles/llm_router/defaults/main/56-static-virtual-keys.yml"
    keys = yaml.safe_load(key_file.read_text())["_llm_router_static_virtual_keys_core"]
    hindsight_key = next(key for key in keys if key["alias"] == "hindsight")
    observed_peak = sum(replica["peak_model_calls_per_minute"] for replica in replicas)
    defaults = yaml.safe_load((REPO_ROOT / "roles/hindsight_docker/defaults/main.yml").read_text())
    per_replica_parallelism = int(defaults["hindsight_docker_retain_llm_max_concurrent"])
    assert all(int(replica["retain_max_concurrent"]) == per_replica_parallelism for replica in replicas)
    assert hindsight_key["rpm_limit"] == per_replica_parallelism * len(replicas) * 60
    assert hindsight_key["rpm_limit"] >= observed_peak * 5


def test_base_scope_is_bounded_like_retain() -> None:
    rendered = render()
    assert '"1"' in env_line(rendered, "HINDSIGHT_API_LLM_MAX_CONCURRENT")
    assert '"1"' in env_line(rendered, "HINDSIGHT_API_LLM_MAX_RETRIES")
    assert '"1"' in env_line(rendered, "HINDSIGHT_API_CONSOLIDATION_LLM_PARALLELISM")


def test_no_master_key_variable_reaches_the_compose_render() -> None:
    # The template only ever interpolates hindsight_docker_llm_api_key.
    assert "ai_orchestration_model_api_key" not in TEMPLATE_PATH.read_text()
    rendered = render({"hindsight_docker_llm_api_key": "sk-hindsight-test"})
    assert "sk-hindsight-test" in env_line(rendered, "HINDSIGHT_API_LLM_API_KEY")


def test_defaults_carry_no_master_key_fallback() -> None:
    # hindsight_docker_llm_api_key must resolve only to the dedicated
    # per-caller key (or the HINDSIGHT_LLM_API_KEY env override) and fail
    # loudly via `mandatory()` when neither is set -- never fall through to
    # the shared router credential.
    defaults = (REPO_ROOT / "roles/hindsight_docker/defaults/main.yml").read_text()
    assert "ai_orchestration_model_api_key" not in defaults
    assert "hindsight_docker_llm_api_key" in defaults
    assert "mandatory(" in defaults


def test_llm_requests_switch_thinking_off_for_the_base_and_retain_scopes() -> None:
    rendered = render()
    expected = {"chat_template_kwargs": {"enable_thinking": False}}
    for key in ("HINDSIGHT_API_LLM_EXTRA_BODY", "HINDSIGHT_API_RETAIN_LLM_EXTRA_BODY"):
        value = env_line(rendered, key).split(":", 1)[1].strip()
        assert json.loads(yaml.safe_load(value)) == expected


if __name__ == "__main__":
    import sys

    import pytest

    sys.exit(pytest.main([__file__, "-v"]))
