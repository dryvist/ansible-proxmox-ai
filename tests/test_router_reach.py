"""Router contracts a path outside the narrow selector rules reaches."""

from __future__ import annotations

import importlib
import json
from collections.abc import Iterator
from pathlib import Path

import pytest
import yaml

from test_contract_scope_mapping import SELECTOR, router_paths, run_selector
from test_router_shard_weights import router_shards_module

router_reach = importlib.import_module("router_reach")


@pytest.fixture
def reach_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    """A repo where test_a.yml imports a task that names role foo, and test_b.yml reads nothing."""
    files = {
        "tests/llm_router/test_a.yml": "- hosts: localhost\n  tasks:\n"
                                       "    - ansible.builtin.import_tasks: tasks/a.yml\n",
        "tests/llm_router/tasks/a.yml": "- ansible.builtin.include_role:\n    name: foo\n",
        "tests/llm_router/test_b.yml": "# Not loaded: inventory/group_vars/all/z.yml\n"
                                       "- hosts: localhost\n  tasks: []\n",
        "tests/llm_router/test_dynamic.yml": "- hosts: localhost\n  tasks:\n"
                                             "    - ansible.builtin.include_tasks: \"{{ pick }}\"\n",
        "tests/unrelated.yml": "- hosts: localhost\n  tasks: []\n",
        "roles/foo/tasks/main.yml": "- ansible.builtin.include_vars:\n"
                                    "    file: ../../inventory/group_vars/all/x.yml\n",
        "roles/foo/defaults/main.yml": "foo_enabled: true\n",
        "roles/foo/README.md": "See inventory/group_vars/all/y.yml.\n",
        "roles/foo/docs/usage.yml": "See inventory/group_vars/all/y.yml.\n",
        "inventory/group_vars/all/x.yml": "x: true\n",
        "inventory/group_vars/all/y.yml": "y: true\n",
        "inventory/group_vars/all/z.yml": "z: true\n",
    }
    for relative, content in files.items():
        (tmp_path / relative).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / relative).write_text(content)
    registry = tmp_path / "router-contracts.yml"
    registry.write_text(yaml.safe_dump({"contracts": [
        ["tests/llm_router/test_a.yml"], ["tests/llm_router/test_b.yml"],
        ["tests/llm_router/test_dynamic.yml"]]}))
    monkeypatch.setattr(router_shards_module, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(router_shards_module, "ROUTER_CONTRACTS_FILE", registry)
    caches = [router_reach._code, router_reach._role_files,
              router_reach._support_files, router_reach._references]
    for cache in caches:
        cache.cache_clear()
    yield tmp_path
    for cache in caches:
        cache.cache_clear()


@pytest.mark.parametrize(("path", "expected"), [
    # Read through the role the imported task names
    ("inventory/group_vars/all/x.yml", ["test_a.yml", "test_dynamic.yml"]),
    # The role README and a comment name it, but nothing loads it
    ("inventory/group_vars/all/y.yml", ["test_dynamic.yml"]),
    ("inventory/group_vars/all/z.yml", ["test_dynamic.yml"]),
    ("roles/foo/defaults/main.yml", ["test_a.yml", "test_dynamic.yml"]),
    ("requirements.yml", ["test_a.yml", "test_b.yml", "test_dynamic.yml"]),
])
def test_router_path_entries_follow_what_each_contract_reads(
    reach_repo: Path, path: str, expected: list[str],
) -> None:
    matrix = router_shards_module.load_router_contracts()

    selected = router_reach.router_path_entries([path], matrix)

    assert [Path(entry[0]).name for entry in selected] == expected


def test_role_readme_selects_no_router_contracts_but_role_data_does() -> None:
    readme = json.loads(run_selector("roles/llm_router/README.md").stdout)
    matrix_doc = json.loads(run_selector("roles/llm_router/files/app-agents/MATRIX.md").stdout)

    assert readme["llm_router_playbooks"] == []
    assert "tests/llm_router/test_mcp_gateway_contract.yml" in router_paths(matrix_doc["llm_router_playbooks"])


def test_unrelated_audited_input_skips_router_contracts(reach_repo: Path) -> None:
    selected = router_reach.router_path_entries(
        ["tests/unrelated.yml"], [["tests/llm_router/test_b.yml"]],
    )

    assert selected == []


@pytest.mark.parametrize("path", [
    "ansible.cfg",
    "requirements.yml",
    ".github/requirements-ci.txt",
    ".github/router-contracts.yml",
    ".github/workflows/_llm-router-contract.yml",
    ".github/actions/router-deps/action.yml",
    ".github/actions/galaxy-git-refs/action.yml",
    "llm-models.d/00-core.yml",
    "roles/llm_router/files/requirements.in",
    "roles/llm_router/files/requirements.txt",
    "./roles/llm_router/files/requirements.in",
])
def test_shared_router_inputs_select_the_complete_matrix(path: str) -> None:
    matrix = router_shards_module.load_router_contracts()

    assert router_reach.router_path_entries([path], matrix) == matrix


@pytest.mark.parametrize("path", [
    "unexpected-input.cfg",
    "inventory/group_vars/all/deleted.yml",
    "roles/foo/defaults/main/renamed.yml",
])
def test_unknown_deleted_or_renamed_inputs_fail_closed(reach_repo: Path, path: str) -> None:
    matrix = router_shards_module.load_router_contracts()

    assert router_reach.router_path_entries([path], matrix) == matrix


def test_role_documentation_is_not_a_runtime_input(reach_repo: Path) -> None:
    matrix = [["tests/llm_router/test_a.yml"]]

    assert router_reach.router_path_entries(["roles/foo/README.md"], matrix) == []
    assert router_reach.router_path_entries(["roles/foo/docs/usage.yml"], matrix) == []


def test_full_pytest_selection_runs_the_registry_contract() -> None:
    data_contract = yaml.safe_load((SELECTOR.parents[1] / "workflows/_data-contract.yml").read_text())
    router = yaml.safe_load((SELECTOR.parents[1] / "workflows/_llm-router-contract.yml").read_text())

    run_registry = data_contract["jobs"]["llm-router-contract"]["with"]["run_registry"]
    assert "'\"tests/\"'" in run_registry
    assert "inputs.run_registry" in router["jobs"]["llm-router-registry-contract"]["if"]
    assert "inputs.run_registry" in router["jobs"]["router-contract-dependencies"]["if"]
