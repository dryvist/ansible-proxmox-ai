from __future__ import annotations

import os
import subprocess
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "searxng_docker"
SECRET_DOMAINS = REPO_ROOT / "inventory/group_vars/all/openbao_secrets/10-domains.yml"


def test_compose_renders_upstream_single_container_contract() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/searxng_docker/test_compose_contract.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        env={**os.environ, "SEARXNG_SECRET_KEY": "searxng-env-test-key"},
        check=True,
    )


def test_disabled_gate_skips_every_role_task_without_a_secret_key() -> None:
    env = {key: value for key, value in os.environ.items() if key != "SEARXNG_SECRET_KEY"}
    subprocess.run(
        [
            "ansible-playbook",
            "tests/searxng_docker/test_gate_skip.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        env=env,
        check=True,
    )


def test_secret_key_prefers_bao_and_falls_back_to_the_environment() -> None:
    defaults = yaml.safe_load((ROLE_ROOT / "defaults" / "main.yml").read_text(encoding="utf-8"))
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "main.yml").read_text(encoding="utf-8"))

    assert defaults["searxng_docker_image"] == "docker.io/searxng/searxng:2026.11.29-8fb6347d1"
    assert defaults["searxng_docker_port"] == 8080
    assert defaults["searxng_docker_enabled"] is False
    assert defaults["searxng_docker_engines_keep_only"] == [
        "duckduckgo",
        "brave",
        "wikipedia",
        "github",
        "stackoverflow",
        "arxiv",
    ]
    assert " ".join(defaults["searxng_docker_secret_key"].split()) == (
        "{{ (bao_apps_secrets | default({})).searxng_secret_key "
        "| default(lookup('env', 'SEARXNG_SECRET_KEY'), true) }}"
    )
    assert all(
        "searxng_docker_enabled | bool" in task["when"] for task in tasks
    )


def test_searxng_secret_leaf_is_declared_in_the_apps_domain() -> None:
    domains = yaml.safe_load(SECRET_DOMAINS.read_text(encoding="utf-8"))
    apps = next(
        domain
        for domain in domains["_openbao_secrets_static_domains_fleet"]
        if domain["name"] == "apps"
    )

    assert {"path": "apps/searxng", "optional": True} in apps["paths"]


def test_apps_domain_is_prefetched_for_searxng_before_its_role_runs() -> None:
    site = yaml.safe_load((REPO_ROOT / "playbooks/site.yml").read_text(encoding="utf-8"))
    orchestration = yaml.safe_load((REPO_ROOT / "playbooks/ai-orchestration.yml").read_text(encoding="utf-8"))
    prefetch = next(play for play in site if play.get("name") == "Pre-fetch resource-domain secrets from OpenBao")
    orchestration_import = next(play for play in site if play.get("import_playbook") == "ai-orchestration.yml")
    searxng = next(
        play for play in orchestration if play.get("name") == "Configure SearXNG web search API"
    )

    assert "searxng_group" in prefetch["hosts"].split(":")
    assert site.index(prefetch) < site.index(orchestration_import)
    assert searxng["hosts"] == "searxng_group"


def test_inventory_tag_targets_the_gated_role_play() -> None:
    inventory_source = (REPO_ROOT / "inventory/load_tofu/add_lxc_host_groups.yml.j2").read_text()
    orchestration = (REPO_ROOT / "playbooks/ai-orchestration.yml").read_text()

    assert "['searxng_group']" in inventory_source
    assert "if 'searxng' in (item.value.tags | default([]))" in inventory_source
    assert "hosts: searxng_group" in orchestration
    assert "name: searxng_docker" in orchestration
