"""Cron failure reminders use the managed Hermes cooldown."""

from pathlib import Path

import yaml
from ansible.plugins.filter.core import to_nice_yaml
from jinja2.nativetypes import NativeEnvironment

from _role_files import role_defaults

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def test_managed_cron_failure_repeat_alert_renders_24_hours():
    defaults = role_defaults(ROLE)
    managed = defaults["hermes_agent_managed_config"]
    cron = dict(managed["cron"])
    value = NativeEnvironment().from_string(cron["failure_repeat_alert_hours"]).render(**defaults)
    cron["failure_repeat_alert_hours"] = value

    rendered = yaml.safe_load(to_nice_yaml({**managed, "cron": cron}))

    assert defaults["hermes_agent_cron_failure_repeat_alert_hours"] == 24
    assert rendered["cron"]["failure_repeat_alert_hours"] == 24
