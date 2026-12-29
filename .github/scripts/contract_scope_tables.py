"""Static path and test tables for the contract scope selector."""

from __future__ import annotations

ANSIBLE_TESTS = {
    "tests/repo_guards/test_env_guards_actually_fire.yml",
    "tests/crawl4ai_docker/test_docker_daemon_proxy.yml",
    "tests/openbao_secrets/test_optional_paths_are_gated.yml",
    "tests/openbao_secrets/test_freellmapi_optional_providers.yml",
    "tests/openbao_secrets/test_gpu_profile_inventory_gate.yml",
    "tests/openbao_secrets/test_ungranted_paths_gated.yml",
    "tests/openbao_secrets/verify_hermes_api_key_seed.yml",
    "tests/phoenix_docker/test_compose_render.yml",
    "tests/langfuse_docker/test_stage0_evaluation.yml",
    "tests/langfuse_docker/test_code_eval_compose.yml",
}


PYTEST_PATH_TARGETS = {
    # This pytest module reads the callback; no Ansible contract reads the module.
    "tests/llm_router/test_request_metrics.py": "tests/llm_router/test_request_metrics.py",
    "tests/llm_router/fixtures/seed-key-response-shape.json": "tests/llm_router/test_seed_key_sensitivity_guard.py",
    ".github/workflows/_llm-router-contract.yml": "tests/repo_guards/test_router_contract_batches.py",
    ".github/router-contract-weights.yml": "tests/test_router_shard_weights.py",
}

# Cross-directory imports and root helpers found in the pytest source audit.
# A changed helper selects its consumers, not the helper file itself.
PYTEST_SHARED_PATH_TARGETS = {
    "tests/_group_vars.py": {
        "tests/agentgateway_docker/",
        "tests/llm_router/",
        "tests/test_group_vars_loader.py",
    },
    "tests/_role_files.py": {
        "tests/llm_router/",
        "tests/otel/",
    },
    "tests/_shell_harness_shared.py": {
        "tests/llm_router/",
        "tests/otel/",
    },
    "tests/load/_prompt_catalog.py": {
        "tests/load/test_tier2_burst.py",
    },
    "tests/test_contract_scope_mapping.py": {
        "tests/test_contract_scope_selector.py",
        "tests/test_router_reach.py",
    },
    "tests/test_router_shard_weights.py": {
        "tests/test_router_reach.py",
    },
}

# These files exercise the selector and its router workflow wiring. Their role
# path literals are examples, not product-role inputs.
ROLE_READER_POLICY_TESTS = {
    "tests/test_ci_gate_dispatch.py",
    "tests/test_ci_workflow_policy.py",
    "tests/test_contract_scope_mapping.py",
    "tests/test_contract_scope_router_selector.py",
    "tests/test_contract_scope_selector.py",
    "tests/test_router_reach.py",
    "tests/test_router_shard_weights.py",
    "tests/repo_guards/test_router_contract_batches.py",
}


# Select OTEL test only when checkout contains it
OTEL_CONSUMER_TEST = "tests/otel/test_otel_endpoint_consumers.py"
OTEL_CONSUMER_ROLES = {
    "llm_router", "agent_exec",
    "open_webui", "agentgateway_docker",
}

ROLE_TESTS = {
    "otel": {"tests/otel/"},
    "langfuse_docker": {"tests/langfuse_docker/"},
    "phoenix_docker": set(),
    "clickhouse_docker": {"tests/clickhouse_docker/", "tests/langfuse_docker/test_clickhouse_contract.py"},
    "herdr_server": set(),
    "nixos_deploy": set(),
}
TEST_SCOPES = {target.removeprefix("tests/").rstrip("/")
               for targets in ROLE_TESTS.values() for target in targets if target.endswith("/")}
TEST_SCOPES.update({"llm_router", "inventory_load", "repo_guards",
                    "phoenix_docker", "openbao_secrets"})
