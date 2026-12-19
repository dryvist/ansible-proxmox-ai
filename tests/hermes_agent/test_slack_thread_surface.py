"""Slack reply threading and scheduled output use separate policies."""

from pathlib import Path

from _role_files import role_defaults

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def test_scheduled_cron_output_is_flat_while_regular_replies_remain_threaded():
    d = role_defaults(ROLE)
    reply_in_thread = d["hermes_agent_slack_reply_in_thread"]
    surface = d["hermes_agent_slack_cron_continuable_surface"]
    assert isinstance(reply_in_thread, bool)
    assert reply_in_thread is True
    assert surface == "in_channel"


def test_gateway_lifecycle_notices_stay_off_the_home_channel():
    assert role_defaults(ROLE)["hermes_agent_slack_gateway_restart_notification"] is False
    template = (ROLE / "templates" / "config.yaml.j2").read_text()
    assert (
        "gateway_restart_notification: {{ hermes_agent_slack_gateway_restart_notification | default(false) | to_json }}"
        in template
    )
