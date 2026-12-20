"""Profile Slack channels resolve roster, then OpenBao, then the run environment."""
import json
from pathlib import Path

import yaml
from jinja2 import Environment

from _role_files import role_defaults

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
REPO_ROOT = ROLE_ROOT.parents[1]
BAO = {"splunk-admin": "C0EXAMPLEA", "homelab-admin": "C0EXAMPLEB"}
ENV = {"splunk-admin": "C0EXAMPLEC"}
TRACKER_DEFAULTS = yaml.safe_load(
    (REPO_ROOT / "inventory/group_vars/all/01-agent-roster.yml").read_text()
)["hermes_agent_slack_profile_channels_by_agent"]["hermes"]


def _channels(bao=None, env=None, roster=None):
    expr = role_defaults(ROLE_ROOT)["hermes_agent_slack_profile_channels"]
    jenv = Environment()
    jenv.filters["from_json"] = json.loads
    jenv.globals["lookup"] = lambda kind, name: (env or {}).get(name, "")
    ctx = {
        "ai_agents": roster or {},
        "hermes_agent_id": "hermes",
        "hermes_agent_env_prefix": "HERMES",
        "hermes_agent_slack_profile_channels_by_agent": {"hermes": TRACKER_DEFAULTS},
    }
    if bao is not None:
        ctx["hermes_agent_bao"] = bao
    return jenv.from_string(expr).render(**ctx).strip()


def test_openbao_map_is_used_when_the_roster_has_none():
    assert _channels(bao={"SLACK_PROFILE_CHANNELS": json.dumps(BAO)}) == str({**TRACKER_DEFAULTS, **BAO})


def test_openbao_map_wins_over_the_run_environment():
    env = {"SLACK_HERMES_PROFILE_CHANNELS": json.dumps(ENV)}
    assert _channels(bao={"SLACK_PROFILE_CHANNELS": json.dumps(BAO)}, env=env) == str({**TRACKER_DEFAULTS, **BAO})


def test_environment_still_applies_without_an_openbao_value():
    env = {"SLACK_HERMES_PROFILE_CHANNELS": json.dumps(ENV)}
    assert _channels(bao={}, env=env) == str({**TRACKER_DEFAULTS, **ENV})
    assert _channels(env=env) == str({**TRACKER_DEFAULTS, **ENV})


def test_roster_wins_and_empty_sources_keep_tracker_defaults():
    roster = {"hermes": {"slack": {"profile_channels": ENV}}}
    assert _channels(bao={"SLACK_PROFILE_CHANNELS": json.dumps(BAO)}, roster=roster) == str(
        {**TRACKER_DEFAULTS, **ENV}
    )
    assert _channels() == str(TRACKER_DEFAULTS)


def test_tracker_report_jobs_stay_disabled_until_the_profile_key_is_seeded():
    enabled = role_defaults(ROLE_ROOT)["hermes_agent_tracker_report_enabled"]
    jenv = Environment()
    jenv.filters["bool"] = bool
    context = {
        "llm_router_hermes_tracker_reporter_key_enabled": True,
        "hermes_agent_slack_bot_token": "bot",
        "hermes_agent_slack_app_token": "app",
        "hermes_agent_tracker_report_channels": ["C_TASK", "C_INCIDENT"],
    }
    template = jenv.from_string(str(enabled))
    assert template.render(**context, bao_apps_secrets={}).strip() == "False"
    assert template.render(
        **context,
        bao_apps_secrets={"hermes_tracker_reporter_llm_router_key": "profile-key"},
    ).strip() == "True"
