"""Static path and test tables for the contract scope selector."""

from __future__ import annotations

ANSIBLE_TESTS = {
    "tests/repo_guards/test_env_guards_actually_fire.yml",
    "tests/crawl4ai_docker/test_docker_daemon_proxy.yml",
    "tests/openbao_secrets/test_optional_paths_are_gated.yml",
    "tests/openbao_secrets/test_freellmapi_optional_providers.yml",
    "tests/openbao_secrets/test_gpu_profile_inventory_gate.yml",
    "tests/openbao_secrets/test_ungranted_paths_gated.yml",
    "tests/openbao_secrets/test_hermes_domain_view.yml",
    "tests/openbao_secrets/verify_hermes_api_key_seed.yml",
    "tests/phoenix_docker/test_compose_render.yml",
    "tests/hindsight_docker/test_model_var_confined_to_key_scope.yml",
    "tests/dify_docker/test_db_password.yml",
    "tests/dify_docker/test_admin_password_reset.yml",
    "tests/agent_guest/test_residual_deny_contract.yml",
    "tests/nvidia_gpu_guest/test_floor_required_for_servable.yml",
    "tests/nvidia_gpu_guest/test_cache_only_sync.yml",
    "tests/llamacpp_release/verify_inventory_proxy.yml",
    "tests/llamaindex/test_hardening.yml",
    "tests/llamaindex/test_unit_ordering.yml",
    "tests/llm_gpu_legacy/test_render_host_contract.yml",
    "tests/llm_gpu_legacy/test_render_host_contract_all.yml",
    "tests/langfuse_docker/test_stage0_evaluation.yml",
    "tests/langfuse_docker/test_code_eval_compose.yml",
}


PYTEST_PATH_TARGETS = {
    # This pytest module reads the callback; no Ansible contract reads the module.
    "tests/llm_router/test_request_metrics.py": "tests/llm_router/test_request_metrics.py",
    "roles/dify_docker/templates/docker-compose.yml.j2": "tests/agent_concurrency/test_runner_compose_caps.py",
    "roles/langflow_docker/defaults/main.yml": "tests/agent_concurrency/test_runner_compose_caps.py",
    "roles/langflow_docker/templates/docker-compose.yml.j2": "tests/agent_concurrency/test_runner_compose_caps.py",
    "tests/llm_router/fixtures/seed-key-response-shape.json": "tests/llm_router/test_seed_key_sensitivity_guard.py",
    ".github/scripts/check-installer-sha.sh": "tests/llamacpp_release/test_checksum_gate.py",
    ".github/workflows/fix-installer-sha.yml": "tests/repo_guards/test_release_checksum_workflow_race.py",
    ".github/workflows/_llm-router-contract.yml": "tests/repo_guards/test_router_contract_batches.py",
    ".github/router-contract-weights.yml": "tests/test_router_shard_weights.py",
}

# Cross-directory imports and root helpers found in the pytest source audit.
# A changed helper selects its consumers, not the helper file itself.
PYTEST_SHARED_PATH_TARGETS = {
    "tests/_group_vars.py": {
        "tests/agent_concurrency/test_runner_compose_caps.py",
        "tests/agentgateway_docker/",
        "tests/hindsight_docker/",
        "tests/llm_gpu_engine_roles/",
        "tests/llm_gpu_serving/",
        "tests/llm_router/",
        "tests/specialist_eval/",
        "tests/test_group_vars_loader.py",
    },
    "tests/_role_files.py": {
        "tests/fabric_watchdog/",
        "tests/llm_router/",
        "tests/otel/",
    },
    "tests/_shell_harness_shared.py": {
        "tests/fabric_watchdog/",
        "tests/llm_router/",
        "tests/otel/",
    },
    "tests/load/_prompt_catalog.py": {
        "tests/load/test_tier2_burst.py",
    },
    "tests/config_walk_support.py": {
        "tests/nvidia_gpu_guest/test_userspace.py",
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
    "llm_router", "agent_exec", "dify_docker", "langgraph_docker", "hindsight_docker",
    "open_webui", "agentgateway_docker",
}

# Shared GPU roles share contract families
GPU_PYTEST = {
    "tests/nvidia_gpu_guest/", "tests/llm_gpu_engine_roles/",
    "tests/llm_gpu_legacy/", "tests/llm_gpu_serving/",
    "tests/llamacpp_serving/", "tests/vllm_serving/",
}
GPU_ANSIBLE = {test for test in ANSIBLE_TESTS if test.startswith(
    ("tests/nvidia_gpu_guest/", "tests/llm_gpu_legacy/"))}
ROLE_TESTS = {
    "fabric_watchdog": {"tests/fabric_watchdog/"},
    "otel": {"tests/otel/"},
    "dify_docker": {
        "tests/dify_docker/test_agent_dsl_manifest.py",
        "tests/dify_docker/test_declared_variable_apply.py",
        "tests/dify_docker/test_declared_variable_checks.py",
        "tests/dify_docker/test_declared_variable_config.py",
        "tests/dify_docker/test_declared_variable_provider_nodes.py",
    },
    "langflow_docker": {"tests/agent_concurrency/", "tests/langflow_docker/"},
    "langfuse_docker": {"tests/langfuse_docker/"},
    "hindsight_docker": {"tests/hindsight_docker/"},
    "hindsight_bank_dr": {"tests/hindsight_bank_dr/"},
    "llama_cpp": {"tests/llama_cpp/"},
    "llamacpp_release": {"tests/llamacpp_release/", "tests/llamacpp_serving/"},
    "llamacpp_serving": GPU_PYTEST,
    "vllm_serving": GPU_PYTEST,
    "strata_serving": GPU_PYTEST,
    "nvidia_gpu_guest": GPU_PYTEST,
    "llm_gpu_serving": GPU_PYTEST,
    "llm_model_trial": {"tests/llm_model_trial/"},
    "phoenix_docker": set(),
    "llamaindex": set(),
    "searxng_docker": {"tests/searxng_docker/"},
    "agent_guest": set(),
    "clickhouse_docker": {"tests/clickhouse_docker/", "tests/langfuse_docker/test_clickhouse_contract.py"},
    "herdr_server": set(),
    "herdr_remote": set(),
    "nixos_deploy": set(),
}
TEST_SCOPES = {target.removeprefix("tests/").rstrip("/")
               for targets in ROLE_TESTS.values() for target in targets if target.endswith("/")}
TEST_SCOPES.update({"llm_router", "llm_model_campaign", "inventory_load", "repo_guards",
                    "dify_docker", "phoenix_docker", "openbao_secrets", "llamaindex", "agent_guest"})
