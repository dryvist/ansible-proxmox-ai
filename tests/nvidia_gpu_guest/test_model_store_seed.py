"""Exercise model-store seed coverage against the declared artifact catalog."""

from pathlib import Path
import subprocess

import pytest
import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(("missing_profile", "expected_rc"), [(None, 0), ("16gb", 2)])
def test_seed_coverage_accepts_the_catalog_and_rejects_a_missing_profile(tmp_path, missing_profile, expected_rc):
    seed = yaml.safe_load((REPO_ROOT / "playbooks/llm-model-store-seed.yml").read_text())[1]
    tasks = seed["pre_tasks"][3:]
    for task in tasks:
        include = task.get("ansible.builtin.include_vars")
        if include:
            include["file"] = include["file"].replace("{{ playbook_dir }}/..", str(REPO_ROOT))
    if missing_profile:
        # Drop the profile from the catalog itself. The declared profile set is
        # not derived from the catalog, so the seed coverage assert must reject it.
        tasks.insert(2, {
            "name": "Remove one profile from the artifact catalog",
            "ansible.builtin.set_fact": {
                "llm_gpu_serving_model_artifacts": (
                    "{{ llm_gpu_serving_model_artifacts | selectattr('model_store_profile', 'defined')"
                    " | rejectattr('model_store_profile', 'equalto', '"
                    + missing_profile + "') | list }}"
                ),
            },
        })

    playbook = tmp_path / "seed-coverage.yml"
    playbook.write_text(yaml.safe_dump([{
        "name": "Verify the real seed coverage tasks without downloads",
        "hosts": "localhost",
        "gather_facts": False,
        "tasks": tasks,
    }], sort_keys=False))
    result = subprocess.run(
        ["ansible-playbook", "-i", "localhost,", "-c", "local", str(playbook)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == expected_rc, result.stdout + result.stderr
    if missing_profile:
        assert "all declared model-store profiles" in result.stdout


def _include_roles(node):
    if isinstance(node, dict):
        if "ansible.builtin.include_role" in node:
            yield node["ansible.builtin.include_role"]
        for value in node.values():
            yield from _include_roles(value)
    elif isinstance(node, list):
        for item in node:
            yield from _include_roles(item)


def test_seed_filter_selects_only_the_requested_registered_artifact(tmp_path):
    seed = yaml.safe_load((REPO_ROOT / "playbooks/llm-model-store-seed.yml").read_text())[1]
    tasks = seed["pre_tasks"][3:]
    for task in tasks:
        include = task.get("ansible.builtin.include_vars")
        if include:
            include["file"] = include["file"].replace("{{ playbook_dir }}/..", str(REPO_ROOT))
    tasks.append({
        "name": "Require only the selected Bolt artifact",
        "ansible.builtin.assert": {
            "that": [
                (
                    "llm_model_store_seed_artifacts | map(attribute='artifact_id') | list "
                    "== ['nemotron-bolt-24gb-gguf']"
                ),
            ],
        },
    })
    playbook = tmp_path / "seed-filter.yml"
    playbook.write_text(yaml.safe_dump([{
        "name": "Verify a filtered seed selection without downloads",
        "hosts": "localhost",
        "gather_facts": False,
        "tasks": tasks,
    }], sort_keys=False))
    result = subprocess.run(
        [
            "ansible-playbook", "-i", "localhost,", "-c", "local", str(playbook),
            "--extra-vars", '{"llm_model_store_seed_artifact_ids":["nemotron-bolt-24gb-gguf"]}',
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr


def test_seed_can_select_benchmark_only_qwen4_artifacts(tmp_path):
    seed = yaml.safe_load((REPO_ROOT / "playbooks/llm-model-store-seed.yml").read_text())[1]
    tasks = seed["pre_tasks"][3:]
    for task in tasks:
        include = task.get("ansible.builtin.include_vars")
        if include:
            include["file"] = include["file"].replace("{{ playbook_dir }}/..", str(REPO_ROOT))
    tasks.append({
        "name": "Require the selected Qwen4 quant and sidecar artifacts",
        "ansible.builtin.assert": {
            "that": [
                (
                    "llm_model_store_seed_artifacts | map(attribute='artifact_id') | list "
                    "== ['qwen4-35b-a3b-ud-q4-k-xl', 'qwen4-35b-a3b-mtp-q8-0', "
                    "'qwen4-35b-a3b-mmproj-f16']"
                ),
                "llm_model_store_seed_artifacts | selectattr('use', 'equalto', 'benchmark-only') | list | length == 3",
            ],
        },
    })
    playbook = tmp_path / "seed-qwen4.yml"
    playbook.write_text(yaml.safe_dump([{
        "name": "Verify selected benchmark artifact metadata without downloads",
        "hosts": "localhost",
        "gather_facts": False,
        "tasks": tasks,
    }], sort_keys=False))
    result = subprocess.run(
        [
            "ansible-playbook", "-i", "localhost,", "-c", "local", str(playbook),
            "--extra-vars",
            '{"llm_model_store_seed_artifact_ids":["qwen4-35b-a3b-ud-q4-k-xl",'
            '"qwen4-35b-a3b-mtp-q8-0","qwen4-35b-a3b-mmproj-f16"]}',
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize(
    "playbook",
    ["playbooks/llm-model-store-seed.yml", "playbooks/tasks/llm-model-campaign-run-pass.yml"],
)
def test_model_store_callers_use_the_maintained_guest_role(playbook: str) -> None:
    document = yaml.safe_load((REPO_ROOT / playbook).read_text(encoding="utf-8"))
    store_includes = [
        include
        for include in _include_roles(document)
        if include.get("tasks_from") in {"cache-sync.yml", "verify-model-store-origin-repo.yml"}
    ]

    assert store_includes, playbook
    assert {include["name"] for include in store_includes} == {"nvidia_gpu_guest"}
