"""Router projection ordering contracts for GPU serving."""

from __future__ import annotations

import jinja2
import yaml

from _group_vars import load_group_vars_all
from _inventory_contract import ROUTER_DEFAULTS, _load, _serving_plays


def test_every_gpu_serving_play_is_engine_specific_and_before_the_router():
    plays = _serving_plays()
    hosts = [play.get("hosts") for play in plays]
    router = hosts.index("llm_router_group")
    gpu_plays = [
        play
        for play in plays
        if play.get("hosts") in {
            "llm_gpu_legacy_group",
            "llm_gpu_serving_llama_cpp_group",
            "llm_gpu_serving_vllm_group",
            "llm_gpu_serving_vllm_container_group",
            "llm_gpu_serving_sglang_group",
            "llm_gpu_serving_strata_group",
        }
    ]

    assert len(gpu_plays) == 6
    assert all(hosts.index(play["hosts"]) < router for play in gpu_plays)
    assert all("docker_engine" not in yaml.safe_dump(play) for play in gpu_plays)

    for play in gpu_plays:
        assert "llm_gpu_serving" in play["tags"]
        if play["hosts"] == "llm_gpu_legacy_group":
            continue
        assert play["any_errors_fatal"] is True
        mark_failed = play["tasks"][0]["rescue"][-1]
        assert any(task.get("ansible.builtin.include_tasks") == "tasks/record_isolated_failure.yml" for task in play["tasks"][0]["rescue"])
        assert mark_failed["ansible.builtin.set_fact"]["llm_gpu_engine_convergence_failed"] is True

    router_play = next(play for play in plays if play.get("hosts") == "llm_router_group")
    router_pre_tasks = router_play["pre_tasks"]
    assert "serial" not in router_play
    assert router_play["any_errors_fatal"] is True
    assert router_play["max_fail_percentage"] == 0
    gate = next(
        index for index, task in enumerate(router_pre_tasks)
        if task.get("name") == "Hold router projection until the selected GPU engine is healthy"
    )
    assert any(task.get("name") == "Log the GPU serving health decision before router projection" for task in router_pre_tasks[:gate])
    assert gate >= 2

    failure_task = next(
        task for task in router_pre_tasks
        if task.get("name") == "Resolve failed selected GPU serving guests before router projection"
    )
    failure_expression = failure_task["ansible.builtin.set_fact"][
        "_llm_router_gpu_engine_failures"
    ]
    decision_task = next(
        task for task in router_pre_tasks
        if task.get("name") == "Log the GPU serving health decision before router projection"
    )
    selected_hosts_expression = decision_task["ansible.builtin.debug"]["msg"].split(
        "selected_engine_hosts={{", 1
    )[1].split("}}", 1)[0]
    container_hostvars = {
        "container-gpu-1": {"llm_gpu_engine_convergence_failed": True}
    }
    context = {
        "groups": {"llm_gpu_serving_vllm_container_group": ["container-gpu-1"]},
        "hostvars": container_hostvars,
    }
    env = jinja2.Environment()
    env.filters["extract"] = lambda host, hostvars: hostvars[host]

    failures = env.compile_expression(
        failure_expression.removeprefix("{{").removesuffix("}}").strip()
    )(**context)
    selected_hosts = env.compile_expression(selected_hosts_expression.strip())(**context)

    assert failures == [container_hostvars["container-gpu-1"]]
    assert selected_hosts == 1
    assert router_pre_tasks[gate]["ansible.builtin.assert"]["that"] == [
        "_llm_router_gpu_engine_failures | length == 0"
    ]


def test_router_projects_gpu_profiles_only_when_the_selected_host_group_has_a_member():
    expression = load_group_vars_all()["llm_router_gpu_profiles_enabled"]
    env = jinja2.Environment()

    def render(groups: dict) -> str:
        return env.from_string(expression).render(groups=groups)

    assert render({}) == "False"
    assert render({"llm_gpu_group": []}) == "False"
    assert render({"llm_gpu_group": ["selected-engine-guest"]}) == "True"
    assert _load(ROUTER_DEFAULTS)["llm_router_gpu_profiles_enabled"] is False
