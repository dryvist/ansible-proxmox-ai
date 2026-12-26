"""The read-only ClickHouse user for agent sessions."""

import jinja2
import yaml

from _wall_sql import ROLE, _defaults

PROVISION = "Provision the agent read-only ClickHouse user"
SKIP = "Skip agent reader provisioning when its credential is absent"
GATE_VAR = "clickhouse_docker_agent_reader_password"


def _task(name: str) -> dict:
    tasks = yaml.safe_load((ROLE / "tasks/wall_feed.yml").read_text(encoding="utf-8"))
    return next(task for task in tasks if task.get("name") == name)


def test_agent_reader_is_readonly_limited_to_llm_and_uses_its_secret():
    defaults = _defaults()
    task = _task(PROVISION)["ansible.builtin.command"]["cmd"]
    password = defaults[GATE_VAR]
    settings = jinja2.Template(
        "{{ clickhouse_docker_agent_reader_settings.items() | map('join', ' = ') | join(', ') }}"
    ).render(**defaults)

    assert defaults["clickhouse_docker_agent_reader_user"] == "agent_reader"
    assert "bao_clickhouse_secrets" in password
    assert ".CLICKHOUSE_AGENT_RO_PASSWORD" in password
    assert "default('', true)" in password
    assert settings == "readonly = 1, max_result_rows = 5000, max_execution_time = 5, max_memory_usage = 268435456"
    assert task.count("GRANT ") == 1
    assert "GRANT SELECT ON {{ clickhouse_docker_llm_database }}.*" in task
    assert "WITH REPLACE OPTION" in task
    assert "HOST" not in task


def test_agent_reader_is_skipped_while_its_password_is_absent():
    password = jinja2.Template(_defaults()[GATE_VAR]).render(bao_clickhouse_secrets={})
    env = jinja2.Environment()

    assert password == ""
    assert env.compile_expression(_task(SKIP)["when"])(**{GATE_VAR: password})
    assert not env.compile_expression(_task(PROVISION)["when"])(**{GATE_VAR: password})
    assert "CLICKHOUSE_AGENT_RO_PASSWORD is absent" in _task(SKIP)["ansible.builtin.debug"]["msg"]
