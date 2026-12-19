"""Slack display and cron delivery policy comes from Hermes managed scope."""

from pathlib import Path

import yaml
from ansible.plugins.filter.core import combine
from jinja2.nativetypes import NativeEnvironment

from _role_files import role_defaults
from test_context_limits import _render

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
TASKS = ROLE / "tasks" / "managed_config.yml"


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
                },
                "api_server": {
                    "tool_progress": "off",
                    "interim_assistant_messages": False,
                    "show_reasoning": False,
                },
            }
        },
        "platforms": {
            "slack": {
                "extra": {
                    "cron_continuable_surface": "{{ hermes_agent_slack_cron_continuable_surface }}",
                }
            }
        },
        "platform_hints": {"slack": {"append": "{{ hermes_agent_slack_output_rules }}"}},
        "cron": {
            "wrap_response": False,
            "failure_repeat_alert_hours": "{{ hermes_agent_cron_failure_repeat_alert_hours }}",
        },
    }


def test_managed_cron_surface_reaches_every_rendered_hermes_profile():
    defaults = role_defaults(ROLE)
    managed = defaults["hermes_agent_managed_config"]
    surface_template = managed["platforms"]["slack"]["extra"]["cron_continuable_surface"]
    surface = NativeEnvironment().from_string(surface_template).render(**defaults)
    overlay = {
        "platforms": {"slack": {"extra": {"cron_continuable_surface": surface}}},
        "platform_hints": managed["platform_hints"],
    }

    assert defaults["hermes_agent_slack_cron_continuable_surface"] == "in_channel"
    assert surface == "in_channel"
    assert overlay["platform_hints"]["slack"]["append"] == "{{ hermes_agent_slack_output_rules }}"

    _, default_config = _render("config.yaml.j2", {})
    effective_default = combine(default_config, overlay, recursive=True)
    configs = [("default", effective_default)]
    for profile in defaults["hermes_agent_profiles"]:
        name = profile["name"]
        _, profile_config = _render(
            "config-profile.yaml.j2", {}, hermes_agent_profile=profile
        )
        configs.append((name, combine(profile_config, overlay, recursive=True)))

    for name, effective in configs:
        assert effective["platforms"]["slack"]["extra"]["cron_continuable_surface"] == "in_channel", name
        assert effective["platform_hints"]["slack"]["append"] == (
            "{{ hermes_agent_slack_output_rules }}"
        ), name


def test_slack_output_rules_come_checksummed_from_the_v1_prompt_pack():
    tasks = yaml.safe_load((ROLE / "tasks" / "fetch_profile_souls.yml").read_text())
    by_name = {task["name"]: task for task in tasks}
    read = by_name["Read the v1 Slack output rules on the controller"]
    verify = by_name["Verify the Slack output rules checksum"]
    # The one task that keeps verified text comes last, after every checksum assert.
    keep = tasks[-1]

    assert read["ansible.builtin.uri"]["url"] == (
        "{{ hermes_agent_profile_soul_base }}/agents/hermes/slack-output.md"
    )
    assert read["check_mode"] is False
    assert "hermes_agent_profile_soul_checksums['agents/hermes/slack-output.md']" in (
        verify["ansible.builtin.assert"]["that"][0]
    )
    assert keep["ansible.builtin.set_fact"]["hermes_agent_slack_output_rules"] == (
        "{{ hermes_agent_slack_output_read.content }}"
    )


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
    test_slack_output_rules_come_checksummed_from_the_v1_prompt_pack()
    print("ok  test_slack_output_rules_come_checksummed_from_the_v1_prompt_pack")
    test_managed_config_directory_and_copy_task_deploy_the_native_config_file()
    print("ok  test_managed_config_directory_and_copy_task_deploy_the_native_config_file")
    test_per_profile_templates_leave_slack_and_cron_policy_to_managed_scope()
    print("ok  test_per_profile_templates_leave_slack_and_cron_policy_to_managed_scope")
