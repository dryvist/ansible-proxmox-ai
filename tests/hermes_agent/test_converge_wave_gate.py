"""The Hermes wave gate selects only eligible earlier-wave hosts."""
from pathlib import Path

import yaml
from jinja2 import Environment

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
FACT_NAME = "hermes_agent_earlier_converge_hosts"
GROUPS = {
    "converge_wave_1_group": [
        "wave1-ready", "manual-wave1", "same-run-wave1", "wave1-target", "not-hermes-wave1"
    ],
    "converge_wave_2_group": [
        "wave2-ready", "manual-wave2", "same-run-wave2", "wave2-target", "not-hermes-wave2"
    ],
    "converge_manual_only_group": ["manual-wave1", "manual-wave2"],
    "hermes_agent_group": [
        "wave1-ready", "manual-wave1", "same-run-wave1", "wave1-target",
        "wave2-ready", "manual-wave2", "same-run-wave2", "wave2-target", "neither-target"
    ],
}
PLAY_HOSTS = ["same-run-wave1", "same-run-wave2", "wave1-target", "wave2-target", "neither-target"]


def _earlier_hosts(host):
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "wave_gate.yml").read_text())
    task = next(
        item for item in tasks
        if FACT_NAME in item.get("ansible.builtin.set_fact", {})
    )
    expression = task["ansible.builtin.set_fact"][FACT_NAME]
    env = Environment(autoescape=False)
    env.filters["intersect"] = lambda left, right: [value for value in left if value in right]
    env.filters["difference"] = lambda left, right: [value for value in left if value not in right]
    rendered = env.from_string(str(expression)).render(
        inventory_hostname=host,
        groups=GROUPS,
        ansible_play_hosts_all=PLAY_HOSTS,
    )
    return yaml.safe_load(rendered) or []


def test_earlier_host_selection_covers_all_wave_cases():
    assert _earlier_hosts("wave1-target") == []
    assert _earlier_hosts("wave2-target") == ["wave1-ready"]
    assert _earlier_hosts("neither-target") == ["wave1-ready", "wave2-ready"]


if __name__ == "__main__":
    test_earlier_host_selection_covers_all_wave_cases()
    print("all checks passed")
