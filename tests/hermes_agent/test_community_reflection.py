"""Shared community reflection cron contracts."""

from __future__ import annotations

from _collection_paths import hermes_role_root

import re
from pathlib import Path

from jinja2.nativetypes import NativeEnvironment

from _role_files import role_defaults


ROLE = hermes_role_root("hermes_agent")
EXPECTED_PROMPT = (
    "Daily reflection. Look back at your recent work, your memory and skills, and "
    "what you have seen in Slack, the trackers and the docs. Pick the single most "
    "useful improvement you can suggest: to yourself, another agent, a tool, a "
    "process, a doc, or anything inconsistent or incorrect. Post one short idea: "
    "what you noticed, why it matters, and the concrete change you suggest. First "
    "read the last 24 hours of this channel. Do not repeat an idea that you or "
    "anyone else already posted; build on it instead. Check this job's sent record, "
    "post each idea only once in a rolling 24-hour period, then update that record. "
    "Never include secrets, credentials, host names or addresses. If you have "
    "nothing new worth saying, reply exactly [SILENT]."
)


def _identity_environment(available_tokens: dict[str, str]) -> NativeEnvironment:
    environment = NativeEnvironment()
    environment.filters["regex_replace"] = lambda value, pattern, replacement: re.sub(
        pattern, replacement, value
    )
    environment.globals["lookup"] = lambda _plugin, name: available_tokens.get(name, "")
    return environment


def configured_community_reflection_identities(
    defaults: dict,
    *,
    identity: str = "hermes",
    roster: dict[str, dict] | None = None,
    tokened: set[str] | None = None,
) -> list[str]:
    """Render the dynamic owner list with explicit fixture credentials.

    By default only the original Hermes identity has its channel credentials,
    matching the role's conservative default. Callers can opt additional test
    identities in by supplying their roster keys and token names.
    """
    roster = roster or {}
    candidates = set(roster) | set(defaults["hermes_agent_job_identities_default"]) | {identity}
    tokened = set(defaults["hermes_agent_job_identities_default"]) if tokened is None else tokened
    available_tokens = {
        f"SLACK_{candidate.upper().replace('-', '_')}_{suffix}_TOKEN": "present"
        for candidate in tokened & candidates
        for suffix in ("BOT", "APP")
    }
    environment = _identity_environment(available_tokens)
    return environment.from_string(
        defaults["hermes_agent_community_reflection_identities"]
    ).render(
        ai_agents=roster,
        hermes_agent_job_identities_default=defaults["hermes_agent_job_identities_default"],
        hermes_agent_id=identity,
    )


def test_community_channel_uses_an_empty_default_and_the_expected_runtime_key() -> None:
    defaults = role_defaults(ROLE)
    channel_default = defaults["hermes_agent_community_channel"]

    assert NativeEnvironment().from_string(channel_default).render(
        lookup=lambda _plugin, _name: ""
    ) == ""
    assert NativeEnvironment().from_string(channel_default).render(
        lookup=lambda _plugin, name: (
            "community-channel-value"
            if name == "SLACK_HERMES_COMMUNITY_CHANNEL"
            else "unexpected-key"
        )
    ) == "community-channel-value"


def test_community_reflection_job_renders_for_each_identity_with_both_slack_tokens() -> None:
    defaults = role_defaults(ROLE)
    (job,) = defaults["hermes_agent_direct_cron_jobs_community_reflection"]
    assert job in defaults["hermes_agent_direct_cron_jobs"]

    available_tokens = {
        "SLACK_ALPHA_BOT_TOKEN": "present",
        "SLACK_ALPHA_APP_TOKEN": "present",
        "SLACK_BOT_ONLY_BOT_TOKEN": "present",
        "SLACK_APP_ONLY_APP_TOKEN": "present",
        "SLACK_CURRENT_BOT_TOKEN": "present",
        "SLACK_CURRENT_APP_TOKEN": "present",
    }
    environment = _identity_environment(available_tokens)
    identities = environment.from_string(
        defaults["hermes_agent_community_reflection_identities"]
    ).render(
        ai_agents={
            "alpha": {},
            "bot-only": {},
            "app-only": {},
            "neither": {},
        },
        hermes_agent_job_identities_default=["default-agent"],
        hermes_agent_id="current",
    )

    assert identities == ["alpha", "current"]
    rendered_identities = environment.from_string(job["identities"]).render(
        hermes_agent_community_reflection_identities=identities
    )
    assert rendered_identities == identities

    for identity in rendered_identities:
        enabled = NativeEnvironment().from_string(job["enabled"]).render(
            hermes_agent_community_channel="community-channel-value",
            hermes_agent_slack_bot_token=available_tokens[
                f"SLACK_{identity.upper()}_BOT_TOKEN"
            ],
            hermes_agent_slack_app_token=available_tokens[
                f"SLACK_{identity.upper()}_APP_TOKEN"
            ],
        )
        assert enabled is True
        assert job["deliver"] == "slack:{{ hermes_agent_community_channel }}"


def test_community_reflection_is_disabled_without_channel_or_either_token() -> None:
    defaults = role_defaults(ROLE)
    (job,) = defaults["hermes_agent_direct_cron_jobs_community_reflection"]
    enabled = NativeEnvironment().from_string(job["enabled"])

    assert enabled.render(
        hermes_agent_community_channel="",
        hermes_agent_slack_bot_token="present",
        hermes_agent_slack_app_token="present",
    ) is False
    assert enabled.render(
        hermes_agent_community_channel="community-channel-value",
        hermes_agent_slack_bot_token="",
        hermes_agent_slack_app_token="present",
    ) is False
    assert enabled.render(
        hermes_agent_community_channel="community-channel-value",
        hermes_agent_slack_bot_token="present",
        hermes_agent_slack_app_token="",
    ) is False


def test_community_reflection_prompt_and_daily_schedule_match_the_contract() -> None:
    defaults = role_defaults(ROLE)
    (job,) = defaults["hermes_agent_direct_cron_jobs_community_reflection"]

    assert job["prompt_tail"] == EXPECTED_PROMPT
    assert "rolling 24-hour period" in job["prompt_tail"]
    assert "[SILENT]" in job["prompt_tail"]
    assert job["schedule"] == "17 9 * * *"
    assert job["skill"] == ""
    assert job["enabled_toolsets"] == "{{ hermes_agent_cron_toolsets }}"
