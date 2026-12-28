"""The fabric watchdog runs as the guest's own Hermes user."""
from pathlib import Path

import yaml
from jinja2 import Environment

ROOT = Path(__file__).resolve().parents[2]


def _render(value, **context):
    return Environment().from_string(value).render(**context)


def test_watchdog_user_follows_the_agent_user():
    defaults = yaml.safe_load((ROOT / 'roles/fabric_watchdog/defaults/main.yml').read_text())
    user = defaults['fabric_watchdog_user']
    assert _render(user, hermes_agent_user='specialist') == 'specialist'
    assert _render(user) == 'hermes'
    assert _render(defaults['fabric_watchdog_group'], fabric_watchdog_user='specialist') == 'specialist'
