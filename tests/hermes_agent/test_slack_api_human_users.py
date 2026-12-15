"""Allowed Slack users' user-token posts count as human messages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = ROOT / 'roles/hermes_agent/templates'


def test_api_human_users_follow_the_slack_allowlist():
    assert 'SLACK_API_HUMAN_USERS={{ hermes_agent_slack_allowed_users }}' in (
        TEMPLATES / 'hermes-env.j2').read_text()
    assert ("SLACK_API_HUMAN_USERS={{ hermes_agent_slack_allowed_users if 'slack' in "
            "(hermes_agent_profile.env | default([])) else '' }}") in (
        TEMPLATES / 'hermes-env-profile.j2').read_text()
