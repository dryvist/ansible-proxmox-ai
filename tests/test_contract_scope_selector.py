from __future__ import annotations

import json
import os
import runpy
import subprocess
import sys
from pathlib import Path

import pytest

from test_contract_scope_mapping import (
    CI_GATE, GENERATED_MATRIX, SELECTOR, _copy_router_manifest, _run_in, run_selector,
)

router_path_entries = runpy.run_path(str(SELECTOR.parent / "router_reach.py"))["router_path_entries"]


def _selected_router_paths(selection: dict) -> list[str]:
    return sorted(path for shard in selection["llm_router_playbooks"] for path in shard["playbooks"].split())


@pytest.mark.parametrize("path", [
    "tests/langflow_docker/test_langflow_router_contract.py",
])
def test_component_test_mapping_preserves_exact_pytest_coverage(tmp_path: Path, path: str) -> None:
    # Exercise existing-file selection even when a component is retired in the base branch.
    contract = tmp_path / path
    contract.parent.mkdir(parents=True)
    contract.write_text("")
    _copy_router_manifest(tmp_path)
    result = _run_in(tmp_path, path)
    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert selection["pytest_targets"] == [path]
    assert selection["ansible_tests"] == []
    assert selection["llm_router_playbooks"] == []


def test_component_test_and_known_role_preserve_both_contract_families() -> None:
    path = "tests/langflow_docker/test_langflow_router_contract.py"
    result = run_selector(path, "roles/hindsight_docker/tasks/main.yml")
    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert {path, "tests/hindsight_docker/"} <= set(selection["pytest_targets"])
    assert "tests/" not in selection["pytest_targets"]
    assert "tests/hindsight_docker/test_model_var_confined_to_key_scope.yml" in selection["ansible_tests"]


@pytest.mark.parametrize("path", [
    "roles/unmapped_role/tasks/main.yml",
    "roles/hermes_ui_docker/tasks/main.yml",
    "requirements.yml",
])
def test_component_test_does_not_weaken_full_contract_fallback(path: str) -> None:
    result = run_selector("tests/hermes_ui_docker/test_fleet_board.py", path)
    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    full = json.loads(run_selector("--full").stdout)
    assert selection["pytest_targets"] == full["pytest_targets"] == ["tests/"]
    assert selection["ansible_tests"] == full["ansible_tests"]
    assert selection["run_inventory"]
    assert selection["run_selector_checks"]


def test_hermes_agent_role_selects_its_role_tests() -> None:
    path = "roles/hermes_agent/defaults/main/10-installer-and-bundles.yml"
    result = run_selector(path)

    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert "tests/hermes_agent/" in selection["pytest_targets"]
    expected = router_path_entries([path], GENERATED_MATRIX)
    assert _selected_router_paths(selection) == sorted(path for entry in expected for path in entry)


def test_hermes_agent_group_vars_select_only_the_tests_that_read_them() -> None:
    result = run_selector("inventory/group_vars/hermes_agent_group/00-agent-settings.yml")

    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert "tests/" not in selection["pytest_targets"]
    assert {"tests/hermes_agent/", "tests/openbao_secrets/test_roster_domains.py"} <= set(selection["pytest_targets"])
    assert selection["ansible_tests"] == ["tests/openbao_secrets/test_hermes_domain_view.yml"]
    assert selection["llm_router_playbooks"] == [{"name": "hermes", "playbooks": "tests/llm_router/test_hermes_agents.yml"}]
    assert selection["run_inventory"]
    assert not selection["run_selector_checks"]


def test_hermes_agent_change_set_combines_role_reach_and_group_var_reader() -> None:
    group_vars = "inventory/group_vars/hermes_agent_group/00-agent-settings.yml"
    role_paths = [
        "roles/hermes_agent/defaults/main/100-splunk.yml",
        "roles/hermes_agent/templates/config-profile.yaml.j2",
        "roles/hermes_agent/templates/config.yaml.j2",
        "roles/hermes_agent/templates/hermes-env-profile.j2",
        "roles/hermes_agent/templates/hermes-env.j2",
    ]
    result = run_selector(
        group_vars,
        *role_paths,
        "tests/hermes_agent/test_owned_mcp_servers.py",
        "tests/hermes_agent/test_profile_contract.py",
        "tests/openbao_secrets/test_hermes_domain_view.yml",
    )

    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert "tests/" not in selection["pytest_targets"]
    assert "tests/hermes_agent/" in selection["pytest_targets"]
    assert "tests/openbao_secrets/test_roster_domains.py" in selection["pytest_targets"]
    assert selection["ansible_tests"] == ["tests/openbao_secrets/test_hermes_domain_view.yml"]
    expected_paths = {path for entry in router_path_entries(role_paths, GENERATED_MATRIX) for path in entry}
    expected_paths.add("tests/llm_router/test_hermes_agents.yml")
    assert _selected_router_paths(selection) == sorted(expected_paths)
    assert selection["run_inventory"]


@pytest.mark.parametrize("path", [
    "roles/unmapped_role/tasks/main.yml", "roles/ollama/tasks/main.yml", "pyproject.toml", "unexpected-input.cfg",
])
def test_unmapped_paths_route_to_full_suite(path: str) -> None:
    result = run_selector(path)

    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == json.loads(run_selector("--full").stdout)
    assert f"::warning::unmapped path {path} selects the full suite" in result.stderr


def test_release_back_merge_paths_need_no_contracts() -> None:
    result = run_selector(".release-please-manifest.json", "CHANGELOG.md")

    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert selection["pytest_targets"] == []
    assert selection["llm_router_playbooks"] == []


def test_clickhouse_role_selects_its_existing_contracts() -> None:
    result = run_selector("roles/clickhouse_docker/tasks/main.yml")

    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert selection["pytest_targets"] == [
        "tests/clickhouse_docker/", "tests/langfuse_docker/test_clickhouse_contract.py",
    ]
    assert selection["ansible_tests"] == []


def test_nix_ai_pin_roles_are_mapped_without_contracts() -> None:
    result = run_selector(
        "roles/herdr_server/defaults/main.yml",
        "roles/herdr_remote/defaults/main.yml",
        "roles/nixos_deploy/defaults/main.yml",
    )

    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert selection["pytest_targets"] == []
    assert selection["ansible_tests"] == []


def test_unmapped_yaml_contract_routes_to_full_suite(tmp_path: Path) -> None:
    contract = tmp_path / "tests/phoenix_docker/unmapped-contract.yml"
    contract.parent.mkdir(parents=True)
    contract.write_text("---\n[]\n")
    workflows = tmp_path / ".github/workflows"
    workflows.mkdir(parents=True)
    (workflows / "_llm-router-contract.yml").write_text(
        (CI_GATE.parent / "_llm-router-contract.yml").read_text())
    result = subprocess.run(
        [sys.executable, str(SELECTOR), "tests/phoenix_docker/unmapped-contract.yml"],
        check=False, capture_output=True, text=True, cwd=tmp_path,
    )

    assert result.returncode == 0, result.stderr
    assert "Unmapped" not in result.stderr
    selection, full = json.loads(result.stdout), json.loads(run_selector("--full").stdout)
    assert selection == full


@pytest.mark.parametrize("path", [
    "tests/hermes_agent/test_removed_contract.py",
    "tests/test_removed_contract.py",
    "tests/langfuse_docker/test_code_eval_dispatcher.yml",
])
def test_deleted_test_input_routes_to_full_contracts(path: str) -> None:
    result = run_selector(path)

    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == json.loads(run_selector("--full").stdout)
    assert f"::warning::unmapped path {path} selects the full suite" in result.stderr


def test_changed_python_test_selects_only_that_file() -> None:
    result = run_selector("tests/test_contract_scope_selector.py")

    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert selection["pytest_targets"] == ["tests/test_contract_scope_selector.py"]


@pytest.mark.parametrize(("path", "target"), [
    ("tests/_group_vars.py", "tests/hermes_agent/"),
    ("tests/config_walk_support.py", "tests/hermes_agent/test_remote_connectors_denied.py"),
    ("tests/test_contract_scope_mapping.py", "tests/test_contract_scope_selector.py"),
])
def test_shared_pytest_inputs_select_their_known_consumers(path: str, target: str) -> None:
    result = run_selector(path)

    assert result.returncode == 0, result.stderr
    targets = json.loads(result.stdout)["pytest_targets"]
    assert target in targets
    if path.endswith(".py") and not path.split("/")[-1].startswith("test_"):
        assert path not in targets


def test_unmapped_test_helper_routes_to_full_contracts(tmp_path: Path) -> None:
    helper = tmp_path / "tests/shared_helper.py"
    helper.parent.mkdir(parents=True)
    helper.write_text("def helper(): return True\n")
    _copy_router_manifest(tmp_path)
    result = _run_in(tmp_path, "tests/shared_helper.py")

    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == json.loads(run_selector("--full").stdout)


def test_campaign_only_change_set_selects_the_campaign_suite() -> None:
    result = run_selector(
        "playbooks/tasks/llm-model-campaign-paired-passes.yml",
        "tests/llm_model_campaign/test_paired_campaign.py",
    )

    assert result.returncode == 0, result.stderr
    selection = json.loads(result.stdout)
    assert selection["pytest_targets"] == ["tests/llm_model_campaign/"]
    assert selection["ansible_tests"] == []
    assert selection["llm_router_playbooks"] == []
    assert not selection["run_inventory"]
    assert not selection["run_selector_checks"]


def test_campaign_file_another_suite_reads_keeps_today_scope() -> None:
    result = run_selector("playbooks/tasks/llm-model-campaign-run-pass.yml")

    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["pytest_targets"] == ["tests/"]


def test_report_mode_runs_as_ci_invokes_it(tmp_path: Path) -> None:
    summary = tmp_path / "step-summary"
    result = subprocess.run(
        [sys.executable, str(SELECTOR), "--report"],
        check=False, capture_output=True, text=True,
        env=os.environ | {"GITHUB_STEP_SUMMARY": str(summary)},
    )

    assert result.returncode == 0, result.stderr
    assert "Data Contract selection:" in summary.read_text()
