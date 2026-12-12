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
