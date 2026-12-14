"""Probe runs skip proxy preparation; endpoint resolution stays isolated-only."""

from pathlib import Path

import yaml

PLAY = Path(__file__).resolve().parents[2] / "playbooks" / "agent-egress.yml"
SKIP = "not (hermes_agent_delivery_probe_only | default(false) | bool)"


def _plays():
    return yaml.safe_load(PLAY.read_text())


def test_endpoint_resolution_stays_isolated_and_skips_probe_mode():
    prepare = _plays()[0]
    for task in prepare["pre_tasks"]:
        assert "inventory_hostname in hermes_agent_isolated_hosts" in task["when"]
        assert SKIP in task["when"]
    egress = yaml.safe_load((PLAY.parents[1] / "roles/hermes_agent/tasks/egress.yml").read_text())
    assert egress[0]["ansible.builtin.import_tasks"] == "egress_domains.yml"
    assert egress[0]["when"] == "hermes_agent_is_isolated | bool"


def test_proxy_preparation_runs_for_every_guest_except_probe_mode():
    prepare = _plays()[0]
    assert prepare["tasks"][0]["when"] == SKIP


def test_squid_converge_skips_in_probe_mode():
    squid = _plays()[1]
    block = next(t for t in squid["tasks"] if "block" in t)
    assert block["when"] == SKIP
