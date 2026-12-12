"""Named profiles deliver Slack cron output through routed report channels.

A named profile holds no Slack token, so Hermes cron preflight refuses its
Slack delivery unless the primary gateway's `profile_routes` routes a channel
to that profile. Each configured profile channel must render one route, and a
named profile's single Slack target must move to its routed channel.
"""

from __future__ import annotations

import ast
import json
import re

import yaml
from jinja2 import Environment

from _role_files import include_file, role_defaults
from test_a2a_config import ROLE_ROOT, _gateway_fragment

CHANNELS = {"splunk-admin": "C0EXAMPLE1", "homelab-admin": "C0EXAMPLE2"}
BASE = {
    "hermes_agent_api_server_key": "",
    "hermes_agent_a2a_inbound_enabled": False,
    "hermes_agent_a2a_inbound_port": 9901,
    "hermes_agent_api_max_concurrent_runs": 8,
}

# One string value and one list value: the two report-channel forms side by side.
MULTI_CHANNELS = {"a": "C0EXAMPLE1", "b": ["C0EXAMPLE2", "C0EXAMPLE3"]}


def _profile_deliver_targets(channels: dict) -> dict[str, str]:
    expr = role_defaults(ROLE_ROOT)["hermes_agent_slack_profile_deliver_targets"]
    env = Environment()
    env.filters["regex_replace"] = lambda value, pattern, replacement="": re.sub(
        pattern, replacement, value
    )
    env.filters["zip"] = lambda left, right: zip(left, right)
    rendered = env.from_string(str(expr)).render(hermes_agent_slack_profile_channels=channels)
    return ast.literal_eval(rendered)


def _resolve_deliver(item: dict, channels: dict | None = None, digest_channel: str = "C0HOME") -> str:
    """Evaluate the reconcile task's deliver expressions as Ansible would."""
    task = next(
        t for t in yaml.safe_load((ROLE_ROOT / "tasks" / "reconcile_direct_cron_plan.yml").read_text())
        if t["name"] == "Direct cron | Plan every job"
    )
    env = Environment()
    env.tests["match"] = lambda v, p: re.match(p, str(v)) is not None
    env.filters["regex_replace"] = lambda value, pattern, replacement="": re.sub(pattern, replacement, value)
    ctx = {
        "hermes_agent_cron_dm_pattern": role_defaults(ROLE_ROOT)["hermes_agent_cron_dm_pattern"],
        "hermes_agent_cron_dm_replacement": r"\1local",
        "item": item,
        "hermes_agent_digest_slack_channel": digest_channel,
        "hermes_agent_slack_profile_channels": channels or CHANNELS,
        "hermes_agent_slack_profile_deliver_targets": _profile_deliver_targets(channels or CHANNELS),
    }
    for key in ("_deliver", "_home", "_profile"):
        ctx[key] = env.from_string(task["vars"][key]).render(**ctx).strip()
    return env.from_string(task["vars"]["hermes_agent_direct_deliver"]).render(**ctx).strip()


def _render_nested(value: str, context: dict) -> str:
    rendered = value
    for _ in range(3):
        next_value = Environment().from_string(str(rendered)).render(**context)
        if next_value == rendered:
            break
        rendered = next_value
    return rendered.strip()


def _declared_direct_jobs() -> list[dict]:
    jobs = []
    for path in sorted((ROLE_ROOT / "defaults" / "main").glob("*.yml")):
        for key, value in (yaml.safe_load(path.read_text()) or {}).items():
            if key.startswith("hermes_agent_direct_cron_jobs_") and isinstance(value, list):
                jobs.extend(value)
    return jobs


def _channels(
    env: dict,
    ai_agents: dict | None = None,
    *,
    status_channel: str = "",
    clerk_key_enabled: bool = False,
) -> str:
    """Render the profile-channel default as Ansible would, env lookups stubbed."""
    expr = role_defaults(ROLE_ROOT)["hermes_agent_slack_profile_channels"]
    jenv = Environment()
    jenv.filters["from_json"] = json.loads
    jenv.globals["lookup"] = lambda kind, name: env.get(name, "")
    return jenv.from_string(expr).render(
        ai_agents=ai_agents or {},
        hermes_agent_id="hermes",
        hermes_agent_env_prefix="HERMES",
        hermes_agent_slack_status_channel=status_channel,
        llm_router_hermes_slack_clerk_key_enabled=clerk_key_enabled,
    ).strip()


PROFILE_ROUTE_FLEET = ("splunk-admin", "homelab-admin")


def _two_profile_jobs() -> list[tuple[dict, str]]:
    found = []
    for job in _declared_direct_jobs():
        match = re.search(r"/profiles/([a-z0-9-]+)", str(job.get("hermes_home", "")))
        if match and match.group(1) in PROFILE_ROUTE_FLEET:
            found.append((job, match.group(1)))
    assert found, "the splunk-admin/homelab-admin cron fleet went missing"
    return found
