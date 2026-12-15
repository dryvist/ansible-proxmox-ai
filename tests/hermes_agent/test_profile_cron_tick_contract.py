"""The profile cron tick retirement contract, split from the profile roster tests."""

import yaml

from test_profile_contract import ROLE_ROOT, role_tasks_text


def test_no_profile_gets_a_standalone_cron_tick() -> None:
    """The gateway ticks every profile home and delivers a satellite's Slack
    output through the primary's profile route. A standalone per-profile
    `hermes cron tick` has no adapters and drops that output, so the role
    installs none and removes any left from earlier converges, for every
    profile in hermes_agent_profiles.
    """
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "cron_reconcile.yml").read_text())
    ticks = [
        t for t in tasks
        if "hermes-cron-tick-" in str(t.get("ansible.builtin.cron", {}).get("name", ""))
    ]
    assert len(ticks) == 1
    assert ticks[0]["ansible.builtin.cron"]["state"] == "absent"
    assert "job" not in ticks[0]["ansible.builtin.cron"]
    assert ticks[0]["loop"] == "{{ hermes_agent_profiles | map(attribute='name') | list }}"
    assert "when" not in ticks[0]
    assert "{{ hermes_agent_bin }} cron tick" not in role_tasks_text(ROLE_ROOT)
