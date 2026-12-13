from pathlib import Path

import yaml
from jinja2 import Environment, StrictUndefined


ROOT = Path(__file__).resolve().parents[2]


def test_additional_registry_entry_is_valid_and_maps_to_its_identity():
    registry_file = ROOT / "inventory/load_tofu/hermes_agent_registry.yml"
    registry = yaml.safe_load(registry_file.read_text())["hermes_agent_registry"]
    registry["example-agent"] = {
        "marker": "hermes-example",
        "precedence": 40,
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
