"""Slack display and cron delivery policy comes from Hermes managed scope."""

from pathlib import Path

import yaml

from _role_files import role_defaults
from test_context_limits import _render

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
TASKS = ROLE / "tasks" / "config_and_content.yml"


def test_managed_config_defaults_pin_slack_display_and_cron_delivery():
    managed = role_defaults(ROLE)["hermes_agent_managed_config"]

    assert managed == {
        "display": {
            "platforms": {
                "slack": {
                    "tool_progress": "off",
                    "interim_assistant_messages": False,
                    "long_running_notifications": False,
                    "busy_ack_detail": False,
                    "streaming": False,
                    "show_reasoning": False,
                }
            }
        },
        "cron": {"wrap_response": False},
    }


def test_managed_config_directory_and_copy_task_deploy_the_native_config_file():
    tasks = yaml.safe_load(TASKS.read_text())
    directory = next(
        task for task in tasks
        if task["name"] == "Ensure the Hermes managed config directory exists"
    )
    copy = next(task for task in tasks if task["name"] == "Deploy the Hermes managed config overlay")

    assert directory["ansible.builtin.file"] == {
        "path": "/etc/hermes",
        "state": "directory",
        "owner": "root",
        "group": "root",
        "mode": "0755",
    }
    assert copy["ansible.builtin.copy"] == {
        "content": "{{ hermes_agent_managed_config | to_nice_yaml }}",
        "dest": "/etc/hermes/config.yaml",
        "owner": "root",
        "group": "root",
        "mode": "0644",
    }
    assert copy["notify"] == ["Restart hermes-gateway", "Restart hermes-gateway-public"]


def test_per_profile_templates_leave_slack_and_cron_policy_to_managed_scope():
    for template in ("config.yaml.j2", "config-profile.yaml.j2"):
        _, config = _render(template, {})
        assert "slack" not in config["display"].get("platforms", {})
        assert "wrap_response" not in config.get("cron", {})


if __name__ == "__main__":
    test_managed_config_defaults_pin_slack_display_and_cron_delivery()
    print("ok  test_managed_config_defaults_pin_slack_display_and_cron_delivery")
    test_managed_config_directory_and_copy_task_deploy_the_native_config_file()
    print("ok  test_managed_config_directory_and_copy_task_deploy_the_native_config_file")
    test_per_profile_templates_leave_slack_and_cron_policy_to_managed_scope()
    print("ok  test_per_profile_templates_leave_slack_and_cron_policy_to_managed_scope")
