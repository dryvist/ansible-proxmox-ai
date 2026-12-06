"""Keep Langfuse project-key provisioning opt-in and tied to Hermes KV records."""

from pathlib import Path

import yaml
from jinja2 import Environment


ROOT = Path(__file__).resolve().parents[2]
PLAYBOOK = ROOT / "playbooks/ai-orchestration.yml"


def test_project_key_provisioning_contract():
    plays = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))
    play = next(play for play in plays if play.get("hosts") == "langfuse_group")
    key_task = next(
        task
        for task in play["tasks"]
        if task.get("name") == "Provision Langfuse project API keys for Hermes agents"
    )
    include = key_task["ansible.builtin.include_role"]
    role_vars = key_task["vars"]

    roster = {
        "fixture-with-container": {"container": "fixture-container"},
        "fixture-without-container": {},
    }
    env = Environment()
    env.filters["dict2items"] = lambda agents: [
        {"key": key, "value": value} for key, value in agents.items()
    ]
    derived_agents = env.from_string(
        play["vars"]["langfuse_project_keys_agents"]
    ).render(ai_agents=roster)
    assert yaml.safe_load(derived_agents) == ["fixture-with-container"]
    assert key_task["loop"] == "{{ langfuse_project_keys_agents }}"
    assert key_task["loop_control"]["loop_var"] == "langfuse_project_keys_agent"
    assert include["name"] == "dryvist.homelab.langfuse_project_keys"
    assert key_task["tags"] == ["never", "langfuse_project_keys"]
    assert include["apply"]["tags"] == ["never", "langfuse_project_keys"]
    assert include["apply"]["delegate_to"] == "localhost"
    assert include["apply"]["become"] is False
    assert key_task["run_once"] is True
    assert key_task["no_log"] is True

    assert role_vars["langfuse_project_keys_base_url"] == (
        "http://{{ hostvars[inventory_hostname].container_ip }}:{{ langfuse_docker_web_port }}"
    )
    assert role_vars["langfuse_project_keys_admin_email"] == "{{ langfuse_docker_init_user_email }}"
    assert role_vars["langfuse_project_keys_admin_password"] == "{{ langfuse_docker_init_user_password }}"
    assert role_vars["langfuse_project_keys_org_name"] == "{{ langfuse_docker_init_org }}"
    assert role_vars["langfuse_project_keys_project_name"] == (
        "hermes-{{ langfuse_project_keys_agent }}"
    )
    assert role_vars["langfuse_project_keys_openbao_addr"] == (
        "{{ hostvars['localhost'].openbao_secrets_active_addr }}"
    )
    assert role_vars["langfuse_project_keys_openbao_token"] == "{{ openbao_secrets_converge_writer_token }}"
    assert role_vars["langfuse_project_keys_openbao_mount"] == "{{ openbao_secrets_kv_mount }}"
    assert role_vars["langfuse_project_keys_openbao_path"] == (
        "ai/{{ langfuse_project_keys_agent }}"
    )
    assert role_vars["langfuse_project_keys_public_key_field"] == "LANGFUSE_PUBLIC_KEY"
    assert role_vars["langfuse_project_keys_secret_key_field"] == "LANGFUSE_SECRET_KEY"

    assert role_vars["openbao_secrets_seed_expected_writer_policy"] == "ansible-converge"
    assert role_vars["openbao_secrets_seed_check_capabilities"] == "{{ not ansible_check_mode }}"
    assert role_vars["openbao_secrets_seed_revoke_token"] is False

    converge_block = play["tasks"][0]
    assert converge_block["tags"] == ["langfuse_docker", "observability", "langfuse_project_keys"]


def test_hatchet_eval_project_key_provisioning_contract():
    plays = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))
    play = next(play for play in plays if play.get("hosts") == "langfuse_group")
    key_task = next(
        task
        for task in play["tasks"]
        if task.get("name") == "Provision Langfuse project API keys for Hatchet eval"
    )
    include = key_task["ansible.builtin.include_role"]
    role_vars = key_task["vars"]

    assert include["name"] == "dryvist.homelab.langfuse_project_keys"
    assert include["apply"]["delegate_to"] == "localhost"
    assert include["apply"]["become"] is False
    assert include["apply"]["tags"] == ["never", "langfuse_project_keys"]
    assert key_task["tags"] == ["never", "langfuse_project_keys"]
    assert key_task["run_once"] is True
    assert key_task["no_log"] is True

    assert role_vars["langfuse_project_keys_project_name"] == "hatchet-eval"
    assert role_vars["langfuse_project_keys_openbao_path"] == "apps/hatchet/eval"
    assert role_vars["langfuse_project_keys_public_key_field"] == "hatchet_eval_langfuse_public_key"
    assert role_vars["langfuse_project_keys_secret_key_field"] == "hatchet_eval_langfuse_secret_key"
    assert role_vars["langfuse_project_keys_openbao_token"] == "{{ openbao_secrets_converge_writer_token }}"
    assert role_vars["openbao_secrets_seed_expected_writer_policy"] == "ansible-converge"
    assert role_vars["openbao_secrets_seed_check_capabilities"] == "{{ not ansible_check_mode }}"
    assert role_vars["openbao_secrets_seed_revoke_token"] is False
