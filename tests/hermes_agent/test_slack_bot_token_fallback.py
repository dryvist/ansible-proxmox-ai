"""Slack agents fall back to their own platform-env token fields. Runs bare or under pytest."""
from pathlib import Path

import jinja2
import yaml

ROOT = Path(__file__).resolve().parents[2]
TASKS = ROOT / "roles" / "hermes_agent" / "tasks" / "slack_credentials.yml"


def _task(name: str) -> dict:
    return next(t for t in yaml.safe_load(TASKS.read_text()) if t["name"] == name)


def test_bot_token_fallback_reads_the_agent_specific_field_for_both_agents():
    task = _task("Read the platform bot-token fallback when the agent token is empty")
    lookup = task["ansible.builtin.set_fact"]["hermes_agent_slack_bot_token"]
    assert "'secret/data/platform/ansible/env:SLACK_' ~ (hermes_agent_id | upper) ~ '_BOT_TOKEN'" in lookup
    assert "hermes_agent_id in ['hermes'] + hermes_agent_secondary_identities" in task["when"]
    assert task["no_log"] is True


def test_app_token_platform_field_is_a_fallback_for_secondary_agents_only():
    defaults = yaml.safe_load((ROOT / "roles/hermes_agent/defaults/main/00-agent-capabilities.yml").read_text())
    expression = jinja2.Environment().compile_expression(_task("Read the Hermes Slack app credential")["when"])

    def when(**context):
        return expression(hermes_agent_secondary_identities=defaults["hermes_agent_secondary_identities"], **context)

    assert when(hermes_agent_id="hermes", hermes_agent_slack_app_token="from-domain")
    assert when(hermes_agent_id="donna", hermes_agent_slack_app_token="")
    assert not when(hermes_agent_id="donna", hermes_agent_slack_app_token="from-domain")
    assert when(hermes_agent_id="jarvis", hermes_agent_slack_app_token="")
    assert not when(hermes_agent_id="jarvis", hermes_agent_slack_app_token="from-domain")
    assert not when(hermes_agent_id="pepper", hermes_agent_slack_app_token="")


def test_agent_bot_token_default_disables_ambient_tokens_for_secondary_agents():
    source = (ROOT / "roles/hermes_agent/defaults/main/20-brain-and-slack.yml").read_text()
    assert "if hermes_agent_id not in hermes_agent_secondary_identities else ''" in source


if __name__ == "__main__":
    test_bot_token_fallback_reads_the_agent_specific_field_for_both_agents()
    test_app_token_platform_field_is_a_fallback_for_secondary_agents_only()
    print("all checks passed")
