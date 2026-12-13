from pathlib import Path

import yaml
from jinja2 import Environment, StrictUndefined


ROOT = Path(__file__).resolve().parents[2]


def test_additional_registry_entry_is_valid_and_maps_to_its_identity():
    registry_file = ROOT / "inventory/load_tofu/hermes_agent_registry.yml"
    registry = yaml.safe_load(registry_file.read_text())["hermes_agent_registry"]
    registry["example-agent"] = {
        "marker": "hermes-example",
        "precedence": 50,
        "default": False,
        "identity_marker": True,
        "requires_agent_tag": False,
        "isolated": False,
        "agent_tag": False,
        "supplementary_markers": [],
    }

    inventory_tasks = yaml.safe_load(
        (ROOT / "inventory/load_tofu/add_lxc_host_inventory.yml").read_text()
    )
    mapping = next(
        task["ansible.builtin.add_host"]["hermes_agent_identity"]
        for task in inventory_tasks
        if "ansible.builtin.add_host" in task
    )
    guards = next(
        task["ansible.builtin.assert"]["that"]
        for task in yaml.safe_load(
            (ROOT / "inventory/load_tofu/assert_hermes_identity.yml").read_text()
        )
        if task["name"] == "Reject conflicting or unrecognized Hermes identity markers"
    )

    env = Environment(undefined=StrictUndefined)
    env.filters.update(
        difference=lambda values, selected: [value for value in values if value not in selected],
        intersect=lambda values, selected: [value for value in values if value in selected],
    )
    tags = ["hermes-agent", "hermes-example"]
    context = {
        "hermes_agent_registry": registry,
        "identity_markers": tags,
        "item": {"key": "fixture-example", "value": {"tags": tags}},
        "_ai_agent_by_container": {},
    }

    assert env.from_string(mapping).render(context) == "example-agent"
    assert all(
        env.from_string("{{ " + expression + " }}").render(context) == "True"
        for expression in guards
    )


def test_jarvis_identity_marker_maps_and_joins_the_same_groups_as_donna():
    registry = yaml.safe_load(
        (ROOT / "inventory/load_tofu/hermes_agent_registry.yml").read_text()
    )["hermes_agent_registry"]
    assert registry["jarvis"] == {
        "marker": "hermes-jarvis",
        "precedence": 40,
        "default": False,
        "identity_marker": True,
        "requires_agent_tag": False,
        "isolated": False,
        "agent_tag": False,
        "supplementary_markers": [],
    }
    precedences = [entry["precedence"] for entry in registry.values()]
    assert len(precedences) == len(set(precedences))

    inventory_tasks = yaml.safe_load(
        (ROOT / "inventory/load_tofu/add_lxc_host_inventory.yml").read_text()
    )
    mapping = next(
        task["ansible.builtin.add_host"]["hermes_agent_identity"]
        for task in inventory_tasks
        if "ansible.builtin.add_host" in task
    )
    guards = next(
        task["ansible.builtin.assert"]["that"]
        for task in yaml.safe_load(
            (ROOT / "inventory/load_tofu/assert_hermes_identity.yml").read_text()
        )
        if task["name"] == "Reject conflicting or unrecognized Hermes identity markers"
    )
    group_template = (
        ROOT / "inventory/load_tofu/add_lxc_host_groups.yml.j2"
    ).read_text()

    env = Environment(undefined=StrictUndefined)
    env.filters.update(
        difference=lambda values, selected: [value for value in values if value not in selected],
        intersect=lambda values, selected: [value for value in values if value in selected],
        bool=bool,
    )

    def resolve(tags):
        item = {"key": "fixture-agent", "value": {"tags": tags}}
        context = {
            "hermes_agent_registry": registry,
            "identity_markers": tags,
            "item": item,
            "_ai_agent_by_container": {},
        }
        identity = env.from_string(mapping).render(context)
        assert all(
            env.from_string("{{ " + expression + " }}").render(context) == "True"
            for expression in guards
        )
        groups = yaml.safe_load(
            env.from_string(group_template).render(
                **context,
                _llm_cpu_pool_tags=[],
                _llm_cpu_moe_tag="",
                _llm_cpu_9b_tag="",
                load_tofu_gpu_engine_set_present=False,
                load_tofu_gpu_engine_selector="",
            )
        )
        return identity, groups

    jarvis_identity, jarvis_groups = resolve(["hermes-agent", "hermes-jarvis"])
    donna_identity, donna_groups = resolve(["hermes-agent", "hermes-donna"])

    assert jarvis_identity == "jarvis"
    assert donna_identity == "donna"
    assert "hermes_agent_group" in jarvis_groups
    assert jarvis_groups == donna_groups
