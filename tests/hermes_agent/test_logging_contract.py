from pathlib import Path
import re

import pytest
import yaml
from jinja2 import Environment

from _role_files import role_defaults, role_defaults_text, role_tasks_text


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULTS = role_defaults_text(REPO_ROOT / "roles" / "hermes_agent")
RSYSLOG = (REPO_ROOT / "roles/hermes_agent/templates/hermes-agent-rsyslog.conf.j2").read_text()
TASKS = role_tasks_text(REPO_ROOT / "roles" / "hermes_agent")
DASHBOARD_LOGGING = (
    REPO_ROOT / "roles/hermes_agent/templates/hermes-dashboard-logging.conf.j2"
).read_text()
DASHBOARD_UNIT_TASKS = (
    REPO_ROOT / "roles/hermes_agent/tasks/gateway_and_dashboard_units.yml"
).read_text()


def test_info_is_the_default_log_level_and_stays_overridable() -> None:
    assert "hermes_agent_log_level: INFO" in DEFAULTS
    assert "hermes_agent_log_level: DEBUG" not in DEFAULTS
    for template in ("config.yaml.j2", "config-profile.yaml.j2", "config-public-gateway.yaml.j2"):
        text = (REPO_ROOT / "roles/hermes_agent/templates" / template).read_text()
        assert "level: {{ hermes_agent_log_level }}" in text


def test_rsyslog_routes_unit_children_and_file_logs() -> None:
    assert "$!_SYSTEMD_UNIT startswith 'hermes-'" in RSYSLOG
    assert "($programname == 'systemd' and $msg contains 'hermes-')" in RSYSLOG
    # The agent's own four files each get their own input, tagged with the
    # fixed per-file source type; the agent identity rides separately in the
    # hermes_agent_identity field the ruleset sets. The old undifferentiated
    # *.log glob must stay gone: per-file inputs alongside it would
    # double-ship the three .log files under two tags.
    assert 'File="{{ hermes_agent_log_directory }}/*.log"' not in RSYSLOG
    assert 'File="{{ hermes_agent_log_directory }}/agent.log"' in RSYSLOG
    assert 'File="{{ hermes_agent_log_directory }}/errors.log"' in RSYSLOG
    assert 'File="{{ hermes_agent_log_directory }}/gateway.log"' in RSYSLOG
    assert 'File="{{ hermes_agent_hermes_home }}/a2a_audit.jsonl"' in RSYSLOG
    assert 'Tag="hermes:agent"' in RSYSLOG
    assert 'Tag="hermes:errors"' in RSYSLOG
    assert 'Tag="hermes:gateway"' in RSYSLOG
    assert 'Tag="hermes:a2a_audit"' in RSYSLOG
    assert 'set $!hermes_agent_identity = "{{ hermes_agent_id }}"' in RSYSLOG
    assert 'File="{{ hermes_agent_hermes_home }}/kanban/logs/*.log"' in RSYSLOG
    assert 'File="{{ hermes_agent_hermes_home }}/kanban/boards/*/logs/*.log"' in RSYSLOG
    assert 'File="{{ hermes_agent_hermes_home }}/profiles/{{ _profile.name }}/logs/*.log"' in RSYSLOG
    assert 'Tag="hermes-profile-{{ _profile.name }}"' in RSYSLOG
    assert 'Ruleset="hermes_agent"' in RSYSLOG
    assert 'freshStartTail="off"' in RSYSLOG


@pytest.mark.parametrize(("identity_tags", "roster_identity"), [
    (["hermes-agent"], None),
    (["hermes-agent", "hermes-private"], None),
    (["hermes-agent", "hermes-donna"], None),
    (["hermes-agent", "hermes-jarvis"], None),
    (["hermes-agent", "hermes-pepper"], None),
    ([], "roster-fixture"),
])
def test_rsyslog_paths_follow_inventory_identity_for_every_hermes_host(
    identity_tags: list[str], roster_identity: str | None,
) -> None:
    inventory_tasks = yaml.safe_load(
        (REPO_ROOT / "inventory/load_tofu/add_lxc_host_inventory.yml").read_text()
    )
    add_host = next(task for task in inventory_tasks if "ansible.builtin.add_host" in task)
    identity_expression = add_host["ansible.builtin.add_host"]["hermes_agent_identity"]
    roster_map = {"fixture-hermes": roster_identity} if roster_identity else {}
    identity = Environment(autoescape=False).from_string(identity_expression).render(
        item={"key": "fixture-hermes", "value": {"tags": identity_tags}},
        _ai_agent_by_container=roster_map,
        hermes_agent_registry=yaml.safe_load(
            (REPO_ROOT / "inventory/load_tofu/hermes_agent_registry.yml").read_text()
        )["hermes_agent_registry"],
    )
    if roster_identity:
        assert identity == roster_identity

    group_env = Environment(autoescape=False)
    group_env.filters.update(
        bool=bool,
        intersect=lambda values, selected: [value for value in values if value in selected],
        regex_replace=lambda value, pattern, replacement: re.sub(pattern, replacement, value),
    )
    groups = yaml.safe_load(group_env.from_string(
        (REPO_ROOT / "inventory/load_tofu/add_lxc_host_groups.yml.j2").read_text()
    ).render(
        item={"key": "fixture-hermes", "value": {"tags": identity_tags}},
        _ai_agent_by_container=roster_map,
        _llm_cpu_pool_tags=[],
    ))
    assert "hermes_agent_group" in groups

    defaults = role_defaults(REPO_ROOT / "roles/hermes_agent")
    context = {"hermes_agent_identity": identity, "ai_agents": {identity: {}}}
    env = Environment(autoescape=False)
    for key in ("hermes_agent_id", "hermes_agent_user", "hermes_agent_home",
                "hermes_agent_hermes_home", "hermes_agent_log_directory"):
        context[key] = env.from_string(str(defaults[key])).render(**context)

    env.filters["comment"] = lambda value: f"# {value}"
    rendered = env.from_string(RSYSLOG).render(
        ansible_managed="managed by test",
        hermes_agent_syslog_host="syslog.example.invalid",
        hermes_agent_syslog_port=6514,
        hermes_agent_syslog_queue_max_disk_space="256m",
        hermes_agent_id=context["hermes_agent_id"],
        hermes_agent_hermes_home=context["hermes_agent_hermes_home"],
        hermes_agent_log_directory=context["hermes_agent_log_directory"],
        hermes_agent_profiles=[{"name": "profile-a"}, {"name": "profile-b"}],
    )
    home = context["hermes_agent_hermes_home"]
    assert home == f"/var/lib/{identity}/.hermes"
    for path in (
        f"{home}/logs/agent.log",
        f"{home}/logs/errors.log",
        f"{home}/logs/gateway.log",
        f"{home}/a2a_audit.jsonl",
        f"{home}/kanban/logs/*.log",
        f"{home}/kanban/boards/*/logs/*.log",
        f"{home}/profiles/profile-a/logs/*.log",
        f"{home}/profiles/profile-b/logs/*.log",
    ):
        assert f'File="{path}"' in rendered
    # The per-file source types are fixed for every agent; THIS agent's
    # identity rides in its own field, never another's.
    for stream in ("agent", "errors", "gateway", "a2a_audit"):
        assert f'Tag="hermes:{stream}"' in rendered
    assert f'set $!hermes_agent_identity = "{identity}";' in rendered
    assert 'Tag="hermes-profile-profile-a"' in rendered
    assert 'Tag="hermes-profile-profile-b"' in rendered
    assert "profiles/*/" not in rendered


def _render_rsyslog_for_sample_agent(identity: str) -> str:
    """Render the drop-in for one sample agent, with no roster context."""
    env = Environment(autoescape=False)
    return env.from_string(RSYSLOG).render(
        ansible_managed="managed by test",
        hermes_agent_syslog_host="syslog.example.invalid",
        hermes_agent_syslog_port=6514,
        hermes_agent_syslog_queue_max_disk_space="256m",
        hermes_agent_id=identity,
        hermes_agent_hermes_home=f"/var/lib/{identity}/.hermes",
        hermes_agent_log_directory=f"/var/lib/{identity}/.hermes/logs",
        hermes_agent_profiles=[],
    )


def test_agent_log_files_are_listed_for_a_sample_agent_and_no_agent_is_named() -> None:
    """The four files ship for ANY agent: the render lists them under the
    sample agent's own home with the four fixed source types, and the
    sample's own identity rides in the separate identity field. The file
    inputs name no agent."""
    sample = "sample-agent"
    rendered = _render_rsyslog_for_sample_agent(sample)
    home = f"/var/lib/{sample}/.hermes"
    for path in (
        f"{home}/logs/agent.log",
        f"{home}/logs/errors.log",
        f"{home}/logs/gateway.log",
        f"{home}/a2a_audit.jsonl",
    ):
        assert f'File="{path}"' in rendered
    for stream in ("agent", "errors", "gateway", "a2a_audit"):
        assert f'Tag="hermes:{stream}"' in rendered
    # The agent identity is a separate field, not part of the tag.
    assert f'set $!hermes_agent_identity = "{sample}";' in rendered

    # No agent is named: the fixed "hermes:" prefix on the tags is the
    # product's — the source type, not an agent — so the tags are scrubbed
    # before the roster scan. Everything else the render carries is the
    # sample's own identity, from the role's variables. (Bare "hermes"
    # elsewhere in the config is the product's — the Splunk index name, the
    # hermes-* unit matcher — not an agent.)
    roster = ("hermes", "hermes-private", "donna", "jarvis", "pepper")
    for block in re.findall(r'input\(type="imfile".*?\)\n', rendered, re.DOTALL):
        block = re.sub(r'Tag="hermes:(?:agent|errors|gateway|a2a_audit)"', "", block)
        for identity in roster:
            assert not re.search(
                rf"(?<![\w.-]){re.escape(identity)}(?![\w.-])", block
            ), (identity, block)
    # The unambiguous roster identities appear nowhere in the render at all.
    for identity in roster[1:]:
        assert identity not in rendered, identity


def test_rsyslog_route_is_enabled_and_deployed_by_the_logging_tag() -> None:
    assert "hermes_agent_syslog_route_enabled: true" in DEFAULTS
    play = yaml.safe_load((REPO_ROOT / "playbooks/agents.yml").read_text())[0]
    assert play["hosts"] == "hermes_agent_group"
    runtime = next(task for task in play["tasks"][0]["block"]
                   if task.get("name") == "Include hermes_agent role")
    assert runtime["ansible.builtin.import_role"]["name"] == "hermes_agent"
    assert "openbao_secrets_agent_runtime_selected" in runtime["when"]

    role_tasks = yaml.safe_load((REPO_ROOT / "roles/hermes_agent/tasks/main.yml").read_text())
    logging = next(task for task in role_tasks
                   if task.get("ansible.builtin.import_tasks") == "syslog_route.yml")
    assert set(logging["tags"]) == {"hermes_agent_logging", "hermes_units_gateways"}
    assert logging["when"] == "hermes_agent_syslog_route_enabled | bool"
    finalize_entry = next(task for task in role_tasks
                          if task.get("ansible.builtin.import_tasks") == "finalize.yml")
    assert finalize_entry["tags"] == "hermes_units_gateways"
    finalize = yaml.safe_load((REPO_ROOT / "roles/hermes_agent/tasks/finalize.yml").read_text())
    assert all(task.get("ansible.builtin.import_tasks") != "syslog_route.yml" for task in finalize)

    syslog_tasks = yaml.safe_load((REPO_ROOT / "roles/hermes_agent/tasks/syslog_route.yml").read_text())
    deploy = next(task for task in syslog_tasks
                  if task.get("name") == "Deploy the hermes-agent rsyslog forwarding ruleset")
    assert deploy["ansible.builtin.template"]["src"] == "hermes-agent-rsyslog.conf.j2"
    service = next(task for task in syslog_tasks if task.get("name") == "Enable and start rsyslog")
    assert service["ansible.builtin.systemd"] == {
        "name": "rsyslog", "state": "started", "enabled": True,
    }


def test_dashboard_journal_uses_the_existing_hermes_rsyslog_route() -> None:
    assert "hermes-dashboard.service.d/10-logging.conf" in DASHBOARD_UNIT_TASKS
    assert "src: hermes-dashboard-logging.conf.j2" in DASHBOARD_UNIT_TASKS
    assert "StandardOutput=journal" in DASHBOARD_LOGGING
    assert "StandardError=journal" in DASHBOARD_LOGGING
    assert "SyslogIdentifier=hermes" in DASHBOARD_LOGGING
    assert "$programname startswith 'hermes'" in RSYSLOG


def test_verbose_payload_logging_is_not_forced_on() -> None:
    # Reverted: these two patches forced request/token-usage debug logging on
    # unconditionally, regardless of the configured verbose_logging setting.
    assert "Enable prompt-safe Hermes request size metrics at DEBUG" not in TASKS
    assert "Enable prompt-safe Hermes token usage metrics at DEBUG" not in TASKS
    assert "verbose_logging: true" not in DEFAULTS
