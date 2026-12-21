from __future__ import annotations

import base64
import os
from pathlib import Path
from typing import Any

import yaml
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).parents[2]
PLAYBOOK = ROOT / "playbooks/agent-evals-nightly.yml"


def _walk(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    for task in tasks:
        found.append(task)
        for key in ("block", "rescue", "always"):
            found.extend(_walk(task.get(key, [])))
    return found


def _expression_for(variable: str) -> str:
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[-1]
    task = next(
        task
        for task in _walk(play["tasks"])
        if variable in task.get("ansible.builtin.set_fact", {})
    )
    return task["ansible.builtin.set_fact"][variable]


def test_cribl_hec_url_uses_proxmox_subdomain_and_default_port() -> None:
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[-1]

    assert play["vars"]["_agent_evals_proxmox_subdomain"] == (
        "{{ lookup('ansible.builtin.env', 'PROXMOX_SUBDOMAIN') | default('', true) }}"
    )
    assert play["vars"]["_agent_evals_splunk_hec_url"] == (
        "http://syslog.{{ _agent_evals_proxmox_subdomain }}:"
        "{{ hostvars['localhost']['tofu_data']['constants']['service_ports']['splunk_hec'] | default(8088) }}/services/collector/event"
    )

    source = PLAYBOOK.read_text(encoding="utf-8")
    assert "lookup('ansible.builtin.env', 'SPLUNK_HEC_URL')" not in source
    first = yaml.safe_load(source)[0]
    assert first["ansible.builtin.import_playbook"] == "../inventory/load_tofu.yml"
    endpoint_check = next(
        task
        for task in _walk(play["tasks"])
        if task.get("name") == "Require a configured Cribl HEC endpoint"
    )
    assert "_agent_evals_proxmox_subdomain | length > 0" in endpoint_check[
        "ansible.builtin.assert"
    ]["that"]
    assert "PROXMOX_SUBDOMAIN must be set" in endpoint_check["ansible.builtin.assert"][
        "fail_msg"
    ]


def _template_environment() -> NativeEnvironment:
    env = NativeEnvironment()
    env.filters.update(
        {
            "b64decode": lambda value: base64.b64decode(value).decode("utf-8"),
            "from_yaml": yaml.safe_load,
            "basename": os.path.basename,
            "splitext": os.path.splitext,
        }
    )
    return env


def _agent_source(path: Path) -> dict[str, str]:
    return {
        "source": str(path),
        "content": base64.b64encode(path.read_bytes()).decode("ascii"),
    }


def test_agent_selection_mode_and_expected_event_rows(tmp_path: Path) -> None:
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[-1]
    assert play["vars"]["agent_evals_mode"] == "nightly"

    agent_dir = tmp_path / "agents"
    agent_dir.mkdir()
    evaluated = agent_dir / "fixture-eval.yaml"
    evaluated.write_text(
        "eval:\n  models:\n    - local/production\n    - local/secondary\n",
        encoding="utf-8",
    )
    unevaluated = agent_dir / "fixture-no-eval.yaml"
    unevaluated.write_text("name: fixture-no-eval\n", encoding="utf-8")

    env = _template_environment()
    selected = env.from_string(_expression_for("_agent_evals_agents")).render(
        _agent_evals_agent_sources={
            "results": [_agent_source(evaluated), _agent_source(unevaluated)]
        }
    )
    assert selected == [{"name": "fixture-eval", "models": ["local/production", "local/secondary"]}]

    run_expression = _expression_for("_agent_evals_run_specs")
    sunday_runs = env.from_string(run_expression).render(
        _agent_evals_agents=selected,
        _agent_evals_weekday_utc="0",
        agent_evals_mode="nightly",
    )
    wednesday_runs = env.from_string(run_expression).render(
        _agent_evals_agents=selected,
        _agent_evals_weekday_utc="3",
        agent_evals_mode="weekly",
    )

    assert sunday_runs == [
        {
            "agent": "fixture-eval",
            "mode": "nightly",
            "models": ["local/production", "local/secondary"],
        }
    ]
    assert wednesday_runs == [
        {"agent": "fixture-eval", "mode": "weekly", "model": "local/production"}
    ]
    assert all(run["mode"] == "nightly" for run in sunday_runs)
    assert all(run["mode"] == "weekly" for run in wednesday_runs)

    expected_expression = _expression_for("_agent_evals_expected_events")
    expected = env.from_string(expected_expression)
    sunday_expected = expected.render(
        _agent_evals_run_specs=sunday_runs,
        _agent_evals_night_utc="2026-12-20",
        _agent_evals_start_epoch=1_000,
    )
    wednesday_expected = expected.render(
        _agent_evals_run_specs=wednesday_runs,
        _agent_evals_night_utc="2026-12-23",
        _agent_evals_start_epoch=2_000,
    )
    assert sunday_expected == [
        {
            "agent": "fixture-eval",
            "model": "local/production",
            "mode": "nightly",
            "night": "2026-12-20",
            "deadline_epoch": 11_800,
        },
        {
            "agent": "fixture-eval",
            "model": "local/secondary",
            "mode": "nightly",
            "night": "2026-12-20",
            "deadline_epoch": 11_800,
        },
    ]
    assert wednesday_expected == [
        {
            "agent": "fixture-eval",
            "model": "local/production",
            "mode": "weekly",
            "night": "2026-12-23",
            "deadline_epoch": 59_600,
        },
    ]

    payload_expression = _expression_for("_agent_evals_hec_payloads")
    hec_payloads: list[dict[str, Any]] = []
    for expected_event in sunday_expected + wednesday_expected:
        hec_payloads = env.from_string(payload_expression).render(
            item=expected_event,
            _agent_evals_hec_payloads=hec_payloads,
        )
    assert len(hec_payloads) == len(sunday_expected + wednesday_expected)
    assert all(payload["index"] == "agent_evals" for payload in hec_payloads)


# shortcut: the marker lives on the runner, so a runner restart the same night allows one repeat run; move it to a Splunk check if repeats matter.
def test_nightly_marker_is_written_after_hec_post_and_guards_duplicate_runs() -> None:
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[-1]
    tasks = play["tasks"]

    stat_index = next(
        index
        for index, task in enumerate(tasks)
        if "ansible.builtin.stat" in task
    )
    stat_task = tasks[stat_index]
    assert stat_task["ansible.builtin.stat"]["path"] == (
        "{{ agent_evals_marker_dir }}/{{ _agent_evals_night_utc }}-{{ agent_evals_mode }}"
    )

    end_play = next(
        task
        for task in tasks
        if task.get("ansible.builtin.meta") == "end_play"
    )
    assert end_play["when"] == "_agent_evals_marker_stat.stat.exists"

    mode_assert_index = next(
        index
        for index, task in enumerate(tasks)
        if task.get("name") == "Validate the agent evaluation mode"
    )
    mode_assert = tasks[mode_assert_index]["ansible.builtin.assert"]
    assert mode_assert["that"] == ["agent_evals_mode in ['nightly', 'weekly']"]
    assert mode_assert_index == 0
    assert mode_assert_index < stat_index

    campaign_index = next(
        index
        for index, task in enumerate(tasks)
        if task.get("name") == "Run the agent evaluation campaign"
    )
    assert stat_index < campaign_index
    assert tasks.index(end_play) < campaign_index

    campaign = tasks[campaign_index]
    campaign_tasks = campaign["block"]
    hec_post_index = next(
        index
        for index, task in enumerate(campaign_tasks)
        if task.get("name") == "Post expected agent evaluation events"
    )
    marker_directory_index = next(
        index
        for index, task in enumerate(campaign_tasks)
        if task.get("name") == "Ensure the nightly marker directory exists"
    )
    marker_file_index = next(
        index
        for index, task in enumerate(campaign_tasks)
        if task.get("name") == "Write the nightly marker"
    )
    assert hec_post_index + 1 == marker_directory_index
    assert marker_directory_index + 1 == marker_file_index
    assert campaign_tasks[marker_file_index]["ansible.builtin.file"]["path"] == (
        "{{ agent_evals_marker_dir }}/{{ _agent_evals_night_utc }}-{{ agent_evals_mode }}"
    )
    cleanup = next(
        task
        for task in campaign["always"]
        if task.get("name") == "Remove the temporary prompt workspace"
    )
    assert cleanup in campaign["always"]


def test_secret_and_external_tasks_hide_results() -> None:
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[-1]
    tasks = _walk(play["tasks"])

    for task in tasks:
        action = next(
            (module for module in (
                "community.hashi_vault.vault_kv2_get",
                "ansible.builtin.set_fact",
                "ansible.builtin.uri",
                "ansible.builtin.command",
            ) if module in task),
            None,
        )
        if action == "community.hashi_vault.vault_kv2_get":
            must_hide = True
        elif action == "ansible.builtin.set_fact":
            expression = yaml.safe_dump(task[action])
            must_hide = any(
                secret_source in expression
                for secret_source in (
                    "_agent_evals_splunk_secret",
                    "_agent_evals_youtrack_config",
                    "_agent_evals_runtime_secret_reads",
                )
            )
        elif action == "ansible.builtin.uri":
            must_hide = task[action].get("method") == "POST" and "_agent_evals_splunk_hec_url" in yaml.safe_dump(task[action])
        elif action == "ansible.builtin.command":
            must_hide = "agent-eval-matrix" in yaml.safe_dump(task[action])
        else:
            must_hide = False

        if must_hide:
            assert task.get("no_log") is True, task.get("name")


def test_make_task_passes_the_utc_night_to_the_runner() -> None:
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[-1]
    task = next(
        task
        for task in _walk(play["tasks"])
        if task.get("name") == "Run nightly and weekly agent evaluation matrices"
    )
    assert "'AGENT_EVAL_NIGHT': _agent_evals_night_utc" in task["environment"]

    argv_expression = task["ansible.builtin.command"]["argv"]
    weekly_argv = _template_environment().from_string(argv_expression).render(
        item={"agent": "fixture-eval", "mode": "weekly", "model": "local/production"}
    )
    assert weekly_argv[-4:] == [
        "AGENT=fixture-eval",
        "MODE=weekly",
        "RUNS=4",
        "AGENT_EVAL_MODELS=local/production",
    ]


def test_campaign_play_never_escalates_on_the_controller() -> None:
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[-1]
    assert play["become"] is False
    assert play["vars"]["ansible_become"] is False
