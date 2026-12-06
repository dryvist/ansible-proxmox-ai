"""Agent DSL catalog refs and source verification."""

import ast
import json
from pathlib import Path

from jinja2 import Environment

from _agent_dsl_shared import AGENT_DSLS, IMPORT_LOOP, IMPORT_ONE, _expanded_yaml, _task, _yaml

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def test_catalog_manifest_uses_the_floating_major_ref():
    settings = _yaml(AGENT_DSLS)

    assert settings["dify_docker_agent_dsl_ref"] == "v1"
    assert "dify_docker_agent_dsls" not in settings
    assert "dify_docker_agent_dsl_manifest_sha256" not in settings
    assert "dify_docker_agent_dsl_commit" not in settings
    assert "{{ dify_docker_agent_dsl_ref }}" in AGENT_DSLS.read_text(encoding="utf-8")

    entries = json.loads((FIXTURES / "agent-dsl-manifest.json").read_text(encoding="utf-8"))
    assert entries
    assert all({"name", "path", "sha256"} <= set(entry) for entry in entries)


def test_manifest_entries_keep_their_url_and_sha256_through_public_import():
    tasks = _yaml(IMPORT_LOOP)
    manifest_fetch = _task(tasks, "Fetch the v1 agent DSL catalog manifest")
    manifest_check_read = _task(tasks, "Read the v1 agent DSL catalog manifest into memory for check mode")
    manifest_check_keep = _task(tasks, "Keep the agent DSL catalog manifest in memory during check mode")
    manifest_read = _task(tasks, "Read the v1 agent DSL catalog manifest")
    build_list = _task(tasks, "Build agent DSL URLs from every catalog manifest entry")
    public_fetch = _task(tasks, "Fetch and verify all catalog agent DSLs before importing any")
    public_import = _task(tasks, "Reconcile each catalog agent DSL")
    importer = _expanded_yaml(IMPORT_ONE)
    import_task = _task(importer, "Import the catalog DSL when reconciliation requires it")

    assert manifest_fetch["ansible.builtin.get_url"]["url"] == (
        "{{ dify_docker_agent_dsl_base }}/agents/dify/manifest.json"
    )
    assert "checksum" not in manifest_fetch["ansible.builtin.get_url"]
    assert "not ansible_check_mode" in manifest_fetch["when"]
    assert manifest_check_read["ansible.builtin.uri"]["url"] == (
        "{{ dify_docker_agent_dsl_base }}/agents/dify/manifest.json"
    )
    assert manifest_check_read["ansible.builtin.uri"]["return_content"] is True
    assert manifest_check_read["check_mode"] is False
    assert manifest_check_read["changed_when"] is False
    assert manifest_check_read["no_log"] is True
    assert "ansible_check_mode" in manifest_check_read["when"]
    assert manifest_check_keep["no_log"] is True
    assert all("manifest sha256" not in task.get("name", "").lower() for task in tasks)
    assert manifest_read["ansible.builtin.slurp"]["src"] == (
        "/tmp/dify-agent-dsl-manifest-{{ dify_docker_agent_dsl_ref }}.json"
    )
    assert manifest_read["register"] == "dify_docker_agent_dsl_manifest_file_read"
    assert "not ansible_check_mode" in manifest_read["when"]
    assert "dify_docker_agent_dsl_manifest_content | from_json" in build_list["loop"]
    assert "dify_docker_agent_dsl_manifest_entry.path" in build_list["ansible.builtin.set_fact"][
        "dify_docker_agent_dsls"
    ]
    assert "combine({'url':" in build_list["ansible.builtin.set_fact"]["dify_docker_agent_dsls"]
    assert "selectattr" not in build_list["loop"]
    assert "dify_docker_agent_dsl_manifest_entry.kind" not in str(build_list)
    assert "dify_docker_agent_dsl_manifest_entry.mode" not in str(build_list)

    environment = Environment()
    environment.filters["combine"] = lambda base, extra: {**base, **extra}
    driver = {
        "kind": "driver",
        "mode": None,
        "name": "tier2-rotation",
        "path": "agents/dify/tier2-rotation.dsl.yml",
        "sha256": "a" * 64,
    }
    rendered_entries = ast.literal_eval(
        environment.from_string(build_list["ansible.builtin.set_fact"]["dify_docker_agent_dsls"]).render(
            dify_docker_agent_dsls=[],
            dify_docker_agent_dsl_base="https://raw.example/catalog/v1",
            dify_docker_agent_dsl_manifest_entry=driver,
        )
    )
    assert rendered_entries == [
        {
            **driver,
            "url": "https://raw.example/catalog/v1/agents/dify/tier2-rotation.dsl.yml",
        }
    ]

    assert public_fetch["loop"] == "{{ dify_docker_agent_dsls }}"
    assert public_fetch["ansible.builtin.get_url"]["url"] == "{{ dify_docker_agent_dsl.url }}"
    assert public_fetch["ansible.builtin.get_url"]["checksum"] == (
        "sha256:{{ dify_docker_agent_dsl.sha256 }}"
    )
    assert "not ansible_check_mode" in public_fetch["when"]
    assert public_import["loop"] == "{{ dify_docker_agent_dsls }}"
    assert public_import["ansible.builtin.include_tasks"] == "import_agent_dsl.yml"
    assert "dify_docker_dsl_import_needed | bool" in import_task["when"]
    assert "app_id" in str(importer)
    assert import_task["ansible.builtin.uri"]["body"] == "{{ dify_docker_dsl_import_body }}"
    assert "dify_docker_agent_dsl.mode" not in str(importer)


def test_catalog_and_public_dsl_failures_stop_before_any_import():
    tasks = _yaml(IMPORT_LOOP)
    by_name = {task.get("name"): (index, task) for index, task in enumerate(tasks)}
    manifest_fetch_index, manifest_fetch = by_name["Fetch the v1 agent DSL catalog manifest"]
    public_fetch_index, public_fetch = by_name[
        "Fetch and verify all catalog agent DSLs before importing any"
    ]
    apps_index, _ = by_name["List first page of existing Dify apps (agent DSL catalog hash check)"]
    public_import_index, _ = by_name["Reconcile each catalog agent DSL"]

    assert "ignore_errors" not in manifest_fetch
    assert "failed_when" not in manifest_fetch
    assert "ignore_errors" not in public_fetch
    assert "failed_when" not in public_fetch
    assert manifest_fetch_index < public_fetch_index < apps_index < public_import_index
    assert manifest_fetch["check_mode"] is False
    assert public_fetch["check_mode"] is False
    assert public_fetch["ansible.builtin.get_url"]["checksum"] == (
        "sha256:{{ dify_docker_agent_dsl.sha256 }}"
    )
