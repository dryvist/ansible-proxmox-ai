"""Exercise the native workflow step with recorded CLI processes and failures."""

import json
import os
import re
import runpy
from pathlib import Path
import subprocess
import sys

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = yaml.safe_load((ROOT / ".github/workflows/_llm-router-contract.yml").read_text())
DEPS_ACTION = yaml.safe_load((ROOT / ".github/actions/router-deps/action.yml").read_text())
GALAXY_REFS_ACTION = yaml.safe_load((ROOT / ".github/actions/galaxy-git-refs/action.yml").read_text())
JOB = WORKFLOW["jobs"]["llm-router-contract"]
DEPENDENCIES = WORKFLOW["jobs"]["router-contract-dependencies"]
SELECTOR = runpy.run_path(str(ROOT / ".github/scripts/select-contract-scope.py"))
BATCHES = SELECTOR["router_shards"](SELECTOR["llm_router_matrix"]())
LOOP = JOB["steps"][-1]["run"]


def _replay(tmp_path, batch, failure=""):
    recorded = tmp_path / "calls.jsonl"
    binary = tmp_path / "ansible-playbook"
    binary.write_text(
        f"#!{sys.executable}\n"
        "import json, os, sys\n"
        "with open(os.environ['RECORDED_CALLS'], 'a') as log:\n"
        "    log.write(json.dumps({'pid': os.getpid(), 'argv': sys.argv[1:]}) + '\\n')\n"
        "print('fixture CLI result for', sys.argv[1])\n"
        "sys.exit(17 if sys.argv[1] == os.environ['FAILING_PLAYBOOK'] else 0)\n"
    )
    binary.chmod(0o755)
    result = subprocess.run(
        ["bash", "-euo", "pipefail", "-c", LOOP], cwd=ROOT,
        env=os.environ | {
            "PATH": f"{tmp_path}:{os.environ['PATH']}",
            "PLAYBOOKS": batch["playbooks"], "RECORDED_CALLS": str(recorded),
            "FAILING_PLAYBOOK": failure,
        },
        capture_output=True, text=True, timeout=30,
    )
    calls = [json.loads(line) for line in recorded.read_text().splitlines()]
    return result, calls


def _assert_calls(result, calls, batch):
    paths = batch["playbooks"].split()
    assert sorted(call["argv"] for call in calls) == sorted(
        [path, "-i", "localhost,", "-c", "local"] for path in paths
    )
    assert len({call["pid"] for call in calls}) == len(paths)
    assert result.stdout.count("::group::") == len(paths)
    assert result.stdout.count("::endgroup::") == len(paths)
    assert result.stdout.count("fixture CLI result for") == len(paths)


def test_matrix_paths_are_nonempty_unique_existing_playbooks():
    paths = [path for batch in BATCHES for path in batch["playbooks"].split()]
    assert all(batch["playbooks"].strip() for batch in BATCHES)
    names = [batch["name"] for batch in BATCHES]
    matrix_paths = [path for entry in SELECTOR["llm_router_matrix"]() for path in entry]
    assert len(BATCHES) <= 16
    assert all(name.strip() for name in names)
    assert len(names) == len(set(names))
    assert sorted(paths) == sorted(matrix_paths)
    assert len(paths) == len(set(paths)) == sum(len(entry) for entry in SELECTOR["llm_router_matrix"]())
    assert JOB["strategy"]["matrix"]["shard"] == "${{ fromJSON(inputs.playbooks) }}"
    assert JOB["name"] == "Router contract: ${{ matrix.shard.name }}"
    assert JOB["steps"][-1]["env"]["PLAYBOOKS"] == "${{ matrix.shard.playbooks }}"
    assert JOB["if"] == "${{ !cancelled() && inputs.playbooks != '[]' }}"
    assert all((ROOT / path).is_file() for path in paths)
    assert JOB["strategy"]["fail-fast"] is False
    assert JOB["strategy"]["max-parallel"] == 16
    registry_check = next(step for step in DEPENDENCIES["steps"]
                          if step.get("name") == "Verify selected playbooks are registered")
    assert ".github/router-contracts.yml" in registry_check["run"]
    assert "registry['contracts']" in registry_check["run"]
    assert "This commented playbook list" not in (ROOT / ".github/workflows/_llm-router-contract.yml").read_text()


def test_dependency_cache_tracks_runtime_inputs_and_resolved_galaxy_refs():
    steps = DEPS_ACTION["runs"]["steps"]
    setup = next(step for step in steps if step.get("id") == "setup-python")
    key = next(step for step in steps if step.get("id") == "key")
    cache = next(step for step in steps if step.get("id") == "router-deps-cache")
    miss_installs = [step for step in steps
                     if step.get("if") == "steps.router-deps-cache.outputs.cache-hit != 'true'"]
    refs = GALAXY_REFS_ACTION["runs"]["steps"][0]
    requirements = yaml.safe_load((ROOT / "requirements.yml").read_text())
    moving_git_refs = [entry for entry in requirements["collections"]
                       if entry.get("type") == "git" and not re.fullmatch(r"[0-9a-f]{40}", entry["version"])]

    assert re.fullmatch(r"actions/setup-python@[0-9a-f]{40}", setup["uses"])
    assert setup["with"]["cache-dependency-path"] == ".github/requirements-ci.txt"
    assert key["env"]["HASH"] == "${{ hashFiles('.github/requirements-ci.txt', 'requirements.yml') }}"
    assert key["env"]["REFS"] == "${{ steps.git-refs.outputs.refs }}"
    assert "$RUNNER_OS-$PY-$HASH-$REFS" in key["run"]
    assert cache["uses"] == "actions/cache/restore@55cc8345863c7cc4c66a329aec7e433d2d1c52a9"
    assert ".venv" in cache["with"]["path"]
    assert "~/.ansible/collections" in cache["with"]["path"]
    assert "~/.ansible/roles" in cache["with"]["path"]
    assert len(miss_installs) == 2
    assert 'git ls-remote --exit-code "$url" "$ref"' in refs["run"]
    assert "substr($1, 1, 12)" in refs["run"]
    assert moving_git_refs
    assert any(step.get("uses") == "./.github/actions/galaxy-git-refs" for step in steps)

    lock_check = next(step for step in DEPENDENCIES["steps"]
                      if step.get("name") == "Router lock resolves for the router Python")
    assert "--require-hashes" in lock_check["run"]
    assert "--python-version 3.13" in lock_check["run"]
    assert "-r roles/llm_router/files/requirements.txt" in lock_check["run"]


@pytest.mark.parametrize("batch", BATCHES, ids=lambda batch: batch["name"])
def test_every_contract_executes_its_path_in_an_independent_cli_process(tmp_path, batch):
    result, calls = _replay(tmp_path, batch)
    assert result.returncode == 0, result.stderr
    _assert_calls(result, calls, batch)


@pytest.mark.parametrize("position", ["early", "middle", "late"])
def test_any_failure_reaches_the_gate_after_all_paths_run(tmp_path, position):
    sample = [BATCHES[0], BATCHES[len(BATCHES) // 2], BATCHES[-1]]
    batch = {"batch": "failure-propagation",
             "playbooks": " ".join(item["playbooks"] for item in sample)}
    paths = batch["playbooks"].split()
    index = {"early": 0, "middle": len(paths) // 2, "late": len(paths) - 1}[position]
    result, calls = _replay(tmp_path, batch, failure=paths[index])
    assert result.returncode != 0
    _assert_calls(result, calls, batch)


def _is_playbook(path: Path) -> bool:
    doc = yaml.safe_load(path.read_text())
    return isinstance(doc, list) and any(
        isinstance(item, dict) and {"hosts", "import_playbook", "ansible.builtin.import_playbook"} & set(item)
        for item in doc)


def test_every_router_playbook_is_listed_or_imported_by_a_listed_one():
    listed = {path for batch in BATCHES for path in batch["playbooks"].split()}
    imported = set()
    for path in listed:
        for item in yaml.safe_load((ROOT / path).read_text()):
            for key in ("import_playbook", "ansible.builtin.import_playbook"):
                if isinstance(item, dict) and key in item:
                    imported.add((Path(path).parent / item[key]).as_posix())
    playbooks = {path.relative_to(ROOT).as_posix()
                 for path in (ROOT / "tests/llm_router").glob("*.yml") if _is_playbook(path)}
    assert playbooks - listed - imported == set()
