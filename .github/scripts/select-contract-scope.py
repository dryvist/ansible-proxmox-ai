#!/usr/bin/env python3
"""Select focused contract tests from changed paths."""

from __future__ import annotations

import argparse
import json
import re
import sys
from os import environ
from pathlib import Path
from typing import TypedDict

# runpy needs sibling imports
sys.path.insert(0, str(Path(__file__).resolve().parent))

if __name__ == "__main__" and sys.argv[1:] == ["--report"]:
    event, ref, base, result = (environ.get(key, "") for key in (
        "EVENT_NAME", "GITHUB_REF", "BASE_REF", "SELECT_RESULT"))
    full = (event == "push" and ref in {"refs/heads/main", "refs/heads/develop"}
            or event == "pull_request" and base == "main")
    scope = "full" if full else "failed-unmapped" if result != "success" else "focused"
    with Path(environ["GITHUB_STEP_SUMMARY"]).open("a") as summary:
        summary.write(f"Data Contract selection: {scope}\n")
    raise SystemExit(0)

from contract_scope_campaign import campaign_scope_applies, campaign_selection
from contract_scope_tables import (
    ANSIBLE_TESTS,
    GPU_ANSIBLE,
    GPU_PYTEST,
    OTEL_CONSUMER_ROLES,
    OTEL_CONSUMER_TEST,
    PYTEST_PATH_TARGETS,
    PYTEST_SHARED_PATH_TARGETS,
    ROLE_TESTS,
    ROLE_READER_POLICY_TESTS,
    TEST_SCOPES,
)
from router_shards import (
    RouterShard,
    load_router_contracts,
    router_default_changed_keys,
    router_default_playbooks,
    router_shard_target,
    router_shards,
)
from router_reach import router_path_entries


class Selection(TypedDict):
    pytest_targets: list[str]
    ansible_tests: list[str]
    llm_router_playbooks: list[RouterShard]
    run_inventory: bool
    run_selector_checks: bool


def llm_router_matrix() -> list[list[str]]:
    return load_router_contracts()


def router_imports(matrix: list[list[str]]) -> dict[str, list[str]]:
    importers: dict[str, list[str]] = {}
    for entry in matrix:
        for playbook in entry:
            for target in re.findall(r"import_playbook:\s*(\S+)", Path(playbook).read_text()):
                imported = (Path(playbook).parent / target).as_posix()
                importers.setdefault(imported, []).append(" ".join(entry))
    return importers


def warn_unmapped(path: str) -> None:
    print(f"::warning::unmapped path {path} selects the full suite", file=sys.stderr)


def pytest_role_readers(role: str) -> set[str]:
    """Select Python test files which directly read a changed role."""
    marker = re.compile(rf"(?:roles/|/roles/){re.escape(role)}/")
    targets: set[str] = set()
    for source in Path("tests").rglob("*.py"):
        path = source.as_posix()
        if path in ROLE_READER_POLICY_TESTS:
            continue
        body = source.read_text(errors="ignore")
        if marker.search(body):
            if source.name.startswith("test_"):
                targets.add(path)
            else:
                targets.add(f"{source.parent.as_posix()}/")
    return targets


def full_selection(router_matrix: list[list[str]] | None = None) -> Selection:
    matrix = llm_router_matrix()
    return {
        "pytest_targets": ["tests/"],
        "ansible_tests": sorted(ANSIBLE_TESTS),
        "llm_router_playbooks": router_shards(
            matrix if router_matrix is None else router_matrix, router_shard_target(matrix)),
        "run_inventory": True,
        "run_selector_checks": True,
    }


def select(paths: list[str], base_ref: str = "", head_ref: str = "") -> Selection:
    if campaign_scope_applies(paths):
        return campaign_selection()
    pytest_targets: set[str] = set()
    ansible_tests: set[str] = set()
    router_tests: set[str] = set()
    run_inventory = False
    run_selector_checks = False
    route_full = False
    # General and unknown paths require every contract, including router shards.
    full_paths: list[str] = []
    matrix = llm_router_matrix()
    matrix_by_test = {test: entry for entry in matrix for test in entry}

    def role_scope(role: str, include_router_contracts: bool = True) -> None:
        pytest_targets.update(ROLE_TESTS.get(role, set()))
        if role in OTEL_CONSUMER_ROLES and Path(OTEL_CONSUMER_TEST).is_file():
            pytest_targets.add(OTEL_CONSUMER_TEST)
        ansible_tests.update(test for test in ANSIBLE_TESTS if test.startswith(f"tests/{role}/"))
        if role in {"dify_docker", "langflow_docker", "phoenix_docker"}:
            ansible_tests.add("tests/openbao_secrets/verify_hermes_api_key_seed.yml")
        if role in {"llamacpp_serving", "vllm_serving", "strata_serving", "nvidia_gpu_guest", "llm_gpu_serving"}:
            ansible_tests.update(GPU_ANSIBLE)
        if role == "llm_router":
            # hermes_agent tests read router defaults, so router changes select them
            pytest_targets.update({"tests/llm_gpu_engine_roles/", "tests/hermes_agent/"})
            if include_router_contracts:
                router_tests.update(" ".join(entry) for entry in matrix)

    for raw_path in paths:
        path = raw_path.removeprefix("./")
        if not path:
            continue
        if Path(path).name.lower().startswith("requirements") and Path(path).suffix in {".txt", ".yml", ".yaml"}:
            full_paths.append(path)
            continue
        if path in PYTEST_PATH_TARGETS:
            pytest_targets.add(PYTEST_PATH_TARGETS[path])
        if path.startswith("tests/"):
            parts = Path(path).parts
            owner = parts[1] if len(parts) > 2 else ""
            removed = not Path(path).exists()
            if removed:
                warn_unmapped(path)
                full_paths.append(path)
                continue
            if path in PYTEST_SHARED_PATH_TARGETS:
                pytest_targets.update(PYTEST_SHARED_PATH_TARGETS[path])
                if Path(path).name.startswith("test_"):
                    pytest_targets.add(path)
                continue
            if path == "tests/fixtures/llm-router-target-output.yml":
                role_scope("llm_router")
                continue
            if path in {"tests/inventory_load/tofu_inventory.json", "tests/inventory_load/verify_inventory.yml",
                        "tests/inventory_load/test_ssh_probe_result_selection.yml"}:
                run_inventory = True
                continue
            if owner in TEST_SCOPES and (removed or "fixtures" in parts or "tasks" in parts
                                        or Path(path).name.startswith("_")
                                        or Path(path).name == "conftest.py"
                                        or Path(path).suffix == ".py"
                                        and not Path(path).name.startswith("test_")):
                if owner == "llm_router":
                    role_scope(owner)
                elif owner == "inventory_load":
                    run_inventory = True
                elif owner == "repo_guards":
                    ansible_tests.add("tests/repo_guards/test_env_guards_actually_fire.yml")
                elif owner in ROLE_TESTS:
                    role_scope(owner)
                else:
                    if owner not in {"dify_docker", "phoenix_docker"}:
                        pytest_targets.add(f"tests/{owner}/")
                    ansible_tests.update(test for test in ANSIBLE_TESTS if test.startswith(f"tests/{owner}/"))
                continue
            if path.startswith("tests/llm_router/") and path.endswith((".yml", ".yaml")):
                if path in matrix_by_test:
                    router_tests.add(" ".join(matrix_by_test[path]))
                elif importers := router_imports(matrix).get(path):
                    router_tests.update(importers)
                else:
                    warn_unmapped(path)
                    route_full = True
            elif path.startswith("tests/llm_router/") and path.endswith(".py"):
                # Audited Python-only modules still run the full registry pytest.
                # Fixtures, helpers and removals take the broad owner path above.
                role_scope("llm_router", include_router_contracts=path not in PYTEST_PATH_TARGETS)
            elif Path(path).suffix == ".py" and Path(path).is_file():
                if Path(path).name.startswith("test_"):
                    pytest_targets.add(path)
                elif Path(path).name == "conftest.py":
                    if owner in TEST_SCOPES:
                        role_scope(owner)
                    else:
                        warn_unmapped(path)
                        full_paths.append(path)
                else:
                    warn_unmapped(path)
                    full_paths.append(path)
            elif Path(path).suffix in {".yml", ".yaml"} and Path(path).is_file():
                if path in ANSIBLE_TESTS:
                    ansible_tests.add(path)
                else:
                    warn_unmapped(path)
                    full_paths.append(path)
            elif Path(path).is_dir():
                pytest_targets.add(path)
            else:
                warn_unmapped(path)
                full_paths.append(path)
        elif path.startswith("roles/"):
            if not Path(path).is_file():
                warn_unmapped(path)
                full_paths.append(path)
                continue
            role = path.split("/")[1]
            if role in ROLE_TESTS or role == "llm_router":
                if role == "llm_router" and path.startswith("roles/llm_router/defaults/main/"):
                    role_scope(role, include_router_contracts=False)
                    changed_keys = router_default_changed_keys(path, base_ref, head_ref)
                    if changed_keys is None:
                        route_full = True
                    else:
                        entries, unresolved = router_default_playbooks(path, changed_keys, matrix)
                        if unresolved or not entries:
                            route_full = True
                        else:
                            router_tests.update(" ".join(entry) for entry in entries)
                else:
                    # A role's README is prose; files under the role, like
                    # files/app-agents/MATRIX.md, can be contract data
                    include_role_contracts = path != f"roles/{role}/README.md"
                    role_scope(role, include_router_contracts=include_role_contracts)
                    if include_role_contracts:
                        pytest_targets.update(pytest_role_readers(role))
                        if role != "llm_router":
                            router_tests.update(" ".join(entry)
                                                for entry in router_path_entries([path], matrix))
            else:
                warn_unmapped(path)
                full_paths.append(path)
        elif path.startswith("llm-models.d/"):
            role_scope("llm_router")
            pytest_targets.update(pytest_role_readers("llm_router"))
            pytest_targets.update(GPU_PYTEST | {"tests/llm_model_campaign/", "tests/hermes_agent/"})
            ansible_tests.update(GPU_ANSIBLE)
            run_selector_checks = True
        elif path.startswith("molecule/") and Path(path).parts[1] in {
                directory.name for directory in Path("molecule").iterdir() if directory.is_dir()}:
            # Shared scenario selector owns Molecule execution
            run_selector_checks = True
        elif path == "scripts/generate_servable_aliases.py":
            role_scope("llm_router")
            run_selector_checks = True
        elif path == "scripts/run-ansible.sh":
            pytest_targets.add("tests/test_run_ansible_runner.py")
        elif path == "scripts/verify-pinned-patches.py":
            role_scope("hermes_agent")
        elif path == "renovate.json":
            # Contract tests read the dependency-bot config: tests/llm_router
            # the litellm hold, tests/llamacpp_release the llama.cpp rule,
            # tests/load the prompt-catalog custom manager, and the CI policy
            # test the Hermes compatibility group.
            run_selector_checks = True
            role_scope("llm_router")
            role_scope("llamacpp_release")
            pytest_targets.update({
                "tests/load/test_tier2_burst.py",
                "tests/test_ci_workflow_policy.py",
            })
        elif path.startswith("inventory/group_vars/hermes_agent_group/"):
            # Hermes-only vars: role, inventory load, and tests loading the file
            role_scope("hermes_agent")
            run_inventory = True
            for reader in sorted(test.as_posix() for test in Path("tests").rglob("*")
                                 if test.suffix in {".py", ".yml", ".yaml"}
                                 and not test.name.startswith("test_contract_scope")
                                 and Path(path).name in test.read_text(errors="ignore")):
                if reader in matrix_by_test:
                    router_tests.add(" ".join(matrix_by_test[reader]))
                elif reader.endswith(".py"):
                    pytest_targets.add(reader)
                elif reader in ANSIBLE_TESTS:
                    ansible_tests.add(reader)
                else:
                    warn_unmapped(reader)
                    # Router contracts can load the reader, or the vars through it
                    full_paths += [path, reader]
        elif path.startswith(("inventory/", "group_vars/", "host_vars/", "playbooks/")) or path == "requirements.yml":
            full_paths.append(path)
        elif path == ".github/workflows/_llm-router-contract.yml":
            role_scope("llm_router")
            run_selector_checks = True
        elif path == ".github/router-contracts.yml":
            # Registry edits affect the workflow matrix
            router_tests.update(" ".join(entry) for entry in matrix)
            pytest_targets.update({
                "tests/test_contract_scope_selector.py",
                "tests/test_contract_scope_router_selector.py",
                "tests/test_router_shard_weights.py",
                "tests/test_router_reach.py",
                "tests/repo_guards/test_router_contract_batches.py",
            })
        elif path.startswith((".github/workflows/", ".github/scripts/")) or path == ".github/requirements-ci.txt":
            run_selector_checks = True
            pytest_targets.update({"tests/test_contract_scope_selector.py", "tests/test_contract_scope_router_selector.py",
                                  "tests/test_contract_scope_mapping.py",
                                  "tests/test_ci_workflow_policy.py", "tests/test_ci_gate_dispatch.py",
                                  "tests/test_router_shard_weights.py", "tests/test_router_reach.py",
                                  "tests/repo_guards/test_router_contract_batches.py"})
        elif (path.lower().endswith((".md", ".mdx", ".txt")) or path.startswith("docs/")
              or path == ".release-please-manifest.json"):
            continue
        else:
            warn_unmapped(path)
            full_paths.append(path)

    if route_full or full_paths:
        return full_selection()
    return {
        "pytest_targets": sorted(pytest_targets),
        "ansible_tests": sorted(ansible_tests),
        "llm_router_playbooks": router_shards(
            [entry for entry in matrix if " ".join(entry) in router_tests], router_shard_target(matrix)),
        "run_inventory": run_inventory,
        "run_selector_checks": run_selector_checks,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*")
    parser.add_argument("--paths-file", default="")
    parser.add_argument("--output", default="")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--skip-router", action="store_true",
                        help="omit router shards from a full selection for docs-only promotions")
    parser.add_argument("--base-ref", default="", help="base commit for changed defaults comparison")
    parser.add_argument("--head-ref", default="", help="head commit for changed defaults comparison")
    args = parser.parse_args()
    if args.full:
        result = full_selection()
    else:
        paths = args.paths
        if args.paths_file:
            paths = Path(args.paths_file).read_text().splitlines()
        result = select(paths, args.base_ref, args.head_ref)
    if args.skip_router:
        result["llm_router_playbooks"] = []
    encoded = json.dumps(result, sort_keys=True)
    if args.output:
        with open(args.output, "a", encoding="utf-8") as output:
            for key, value in result.items():
                output.write(f"{key}={json.dumps(value)}\n")
    else:
        print(encoded)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
