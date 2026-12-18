"""The news scout produces evidence-backed, interest-tied suggestions — or silence.

Two prior incidents shape this contract. The daily-status card, given checks
but no endpoints, invented addresses and reported a healthy fabric as a total
outage. And the whole `web` toolset was silently non-functional from first
deploy until 2026-07-31: no search backend package, no API key, so the backend
cascade landed on its keyless firecrawl default and every web_search call
failed — while three card prompts said "using the web toolset" as if it
worked. A news card is maximal fabrication bait: nothing in the estate
contradicts an invented headline.

These tests pin the pieces that keep the card honest:

  - the venv actually gets a working, keyless search backend (ddgs), and
    config.yaml pins the backend so the cascade cannot regress;
  - the prompt requires a this-run URL for every item, caps volume, names the
    dedup memory key, and fails loudly when search is down;
  - the prompt does not promise the impossible reaction-reading loop (upstream
    hard-disables the messaging toolset in every cron context);
  - the interest seed exists, is referenced by the prompt, and stays
    public-safe (this repo is public — technology names only, no addresses);
  - actionable items are routed to board triage via kanban_create, never to a
    louder Slack channel (the 4-channel routing decision, PR #274, routes by
    observation path; suggestions are reading material).

Runs bare (`python3 tests/hermes_agent/test_news_scout_contract.py`) or under
pytest.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml
from jinja2 import Environment
from _role_files import role_defaults, role_tasks_text
from test_context_limits import _render, _sample_limits

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE = REPO_ROOT / "roles" / "hermes_agent"
DEFAULTS = role_defaults(ROLE)
MAIN_TASKS = role_tasks_text(ROLE)
CONFIG_TEMPLATE = (ROLE / "templates" / "config.yaml.j2").read_text()
MCP_PRECHECK = ROLE / "tasks" / "mcp_precheck.yml"

_ENV = Environment(autoescape=False)


def _rendered_prompt() -> str:
    """The card body as the enqueuer renders it (interest seed appended)."""
    return _ENV.from_string(DEFAULTS["hermes_agent_ai_news_cron_prompt"]).render(
        hermes_agent_wiki_path="/var/lib/hermes/wiki",
        hermes_agent_ai_news_interests=DEFAULTS["hermes_agent_ai_news_interests"],
    )


# --- the capability: search must actually exist ------------------------------

def test_the_ddgs_backend_is_installed_into_the_venv() -> None:
    """Without this task the toolset resolves to keyless firecrawl and every
    web_search call fails — measured live in the deployed venv 2026-07-31."""
    assert re.search(r"uv_bin }} pip install\s*\n?\s*--python {{ hermes_agent_venv_python }}\s*\n?\s*ddgs",
                     MAIN_TASKS), "no uv pip install of ddgs into the Hermes venv"


def test_firecrawl_is_off_until_the_self_hosted_service_is_deployed() -> None:
    assert DEFAULTS["hermes_agent_firecrawl_enabled"] is False


def test_config_pins_the_web_backend_to_the_shared_variable() -> None:
    """Use the managed service when enabled; omit search when no backend exists."""
    assert re.search(
        r"^web:\n  backend: \{\{ hermes_agent_web_backend \}\}\n"
        r"\{% if hermes_agent_web_extract_backend %\}\n  extract_backend: \{\{ hermes_agent_web_extract_backend \}\}\n"
        r"\{% endif %\}$",
        CONFIG_TEMPLATE, re.M), "config.yaml.j2 must render web.backend from hermes_agent_web_backend"
    backend_default = DEFAULTS["hermes_agent_web_backend"]
    assert "hermes_agent_research_egress_hosts" in backend_default
    assert "hermes_agent_runtime_egress_hosts" in backend_default
    assert "hermes_agent_id" not in backend_default


def _resolve_web_backend(*, isolated: bool, research_enabled: bool,
                         research_egress: list[str], runtime_egress: list[str],
                         firecrawl: bool = False) -> str:
    environment = Environment(autoescape=False)
    environment.filters["bool"] = bool
    return environment.from_string(DEFAULTS["hermes_agent_web_backend"]).render(
        hermes_agent_firecrawl_enabled=firecrawl,
        hermes_agent_is_isolated=isolated,
        hermes_agent_research_enabled=research_enabled,
        hermes_agent_research_egress_hosts=research_egress,
        hermes_agent_egress_inventory={},
        hermes_agent_runtime_egress_hosts=runtime_egress,
    )


def test_isolated_research_guest_keeps_web_and_search_when_egress_allows_ddgs() -> None:
    backend = _resolve_web_backend(
        isolated=True,
        research_enabled=True,
        research_egress=["duckduckgo.com", "html.duckduckgo.com", "lite.duckduckgo.com"],
        runtime_egress=[".slack.com"],
    )
    assert backend == "ddgs"

    _, config = _render(
        "config.yaml.j2",
        _sample_limits(),
        hermes_agent_is_isolated=True,
        hermes_agent_pepper_research_enabled=True,
        hermes_agent_web_backend=backend,
        hermes_agent_web_extract_backend="",
    )
    assert not ({"web", "search"} & set(config["agent"]["disabled_toolsets"]))


def test_shared_guest_without_firecrawl_has_no_backend_and_disables_web_and_search() -> None:
    backend = _resolve_web_backend(
        isolated=False,
        research_enabled=False,
        research_egress=[],
        runtime_egress=[".slack.com", "docs.cribl.io"],
    )
    assert backend == ""

    _, config = _render(
        "config.yaml.j2",
        _sample_limits(),
        hermes_agent_is_isolated=False,
        hermes_agent_web_backend=backend,
        hermes_agent_web_extract_backend="",
    )
    assert {"web", "search"} <= set(config["agent"]["disabled_toolsets"])


def test_shared_guest_can_use_ddgs_when_its_runtime_egress_allows_a_search_host() -> None:
    assert _resolve_web_backend(
        isolated=False,
        research_enabled=False,
        research_egress=[],
        runtime_egress=["html.duckduckgo.com"],
    ) == "ddgs"


def test_firecrawl_remains_the_preferred_web_backend() -> None:
    assert _resolve_web_backend(
        isolated=True,
        research_enabled=True,
        research_egress=["duckduckgo.com"],
        runtime_egress=[],
        firecrawl=True,
    ) == "firecrawl"


def test_search_toolsets_are_disabled_without_a_backend() -> None:
    _, gateway = _render(
        "config.yaml.j2", _sample_limits(),
        hermes_agent_web_backend="", hermes_agent_web_extract_backend="",
    )
    _, profile = _render(
        "config-profile.yaml.j2", _sample_limits(),
        hermes_agent_web_backend="", hermes_agent_web_extract_backend="",
    )
    for config in (gateway, profile):
        assert {"web", "search"} <= set(config["agent"]["disabled_toolsets"])


def test_search_toolsets_remain_enabled_when_firecrawl_is_configured() -> None:
    _, config = _render(
        "config.yaml.j2", _sample_limits(),
        hermes_agent_web_backend="firecrawl",
        hermes_agent_web_extract_backend="firecrawl",
    )
    assert not ({"web", "search"} & set(config["agent"]["disabled_toolsets"]))


def test_the_converge_asserts_search_availability_before_enabling_cards() -> None:
    """The converge runs the upstream backend resolution in the deployed venv
    and fails if it does not resolve available — ordered before the
    direct-cron reconcile (ai-news is now a plain hermes_agent_direct_cron_jobs
    entry, not a Kanban card — native-cron reframe), so a converge with dead
    search cannot (re-)enable a job that depends on it. This gate is what
    makes 'web works' a precondition for the news scout going live."""
    gate = MAIN_TASKS.find("Assert the configured web search backend resolves as available")
    reconcile = MAIN_TASKS.find("Reconcile the agentic direct-deliver digest crons")
    assert gate != -1, "the availability assertion task is missing"
    assert reconcile != -1, "the direct-cron reconcile task is missing"
    assert gate < reconcile, "the assertion must run before jobs are reconciled"
    assert "_is_backend_available" in MAIN_TASKS, (
        "the gate must run the real upstream availability check, not a proxy")
    precheck = yaml.safe_load(MCP_PRECHECK.read_text())
    search_check = next(task for task in precheck if task.get("name") ==
                        "Assert the configured web search backend resolves as available")
    assert search_check["when"] == "hermes_agent_web_backend | default('') | length > 0"


# --- the prompt contract -----------------------------------------------------

def test_every_item_needs_a_url_retrieved_this_run() -> None:
    p = _rendered_prompt()
    assert "URL that appeared in a tool result THIS run" in p
    assert "never substitute a remembered or plausible-looking URL" in p


def test_search_failure_ends_the_run_instead_of_being_papered_over() -> None:
    assert "if web_search errors or returns nothing, report that in one line" in _rendered_prompt()


def test_volume_is_hard_capped_with_a_silent_floor() -> None:
    p = _rendered_prompt()
    assert "AT MOST 3 suggestions" in p
    assert "No news cleared the bar this run." in p


def test_dedup_and_learning_use_only_what_a_cron_worker_has() -> None:
    """Upstream hard-disables the messaging toolset in every cron context, so a
    cron worker can `hermes send` but can never READ a channel. The old prompt
    told it to learn from reactions on its past posts — an instruction it could
    only fail or fake. The loop must run on memory recall instead."""
    p = _rendered_prompt()
    assert '"ai-news-last"' in p
    assert "recall from memory what the operator recently worked on" in p
    for impossible in ("reaction", "replies to your PAST posts"):
        assert impossible not in p, f"prompt promises channel-reading: {impossible!r}"


def test_actionable_items_route_to_board_triage_not_a_louder_channel() -> None:
    p = _rendered_prompt()
    assert "kanban_create" in p and "news-<slug>-<UTC-date>" in p
    assert "not another\nSlack channel" in p or "not another Slack channel" in p


# --- the interest seed -------------------------------------------------------

def test_the_seed_is_appended_to_the_card_body() -> None:
    assert "INTEREST SEED" in _rendered_prompt(), (
        "the interests var is not rendered into the prompt")


def test_the_seed_is_public_safe() -> None:
    """This repo is public. The seed is technology names only — an IP literal,
    a lookup of the private subdomain, or an FQDN means topology leaked."""
    seed = DEFAULTS["hermes_agent_ai_news_interests"]
    assert not re.search(r"\b\d{1,3}(\.\d{1,3}){3}\b", seed), "IP literal in the interest seed"
    assert "PROXMOX_SUBDOMAIN" not in seed
    assert not re.search(r"\b[\w-]+\.(jacobpevans|local|lan|internal)\b", seed)
    assert "{{" not in seed and "}}" not in seed, "Jinja expression in the interest seed"
    assert "lookup(" not in seed, "Ansible lookup (e.g. env var) in the interest seed"


# --- activation and routing --------------------------------------------------

# test_the_news_card_is_the_canary_lift_off_the_pause_list DELETED
# (native-cron reframe): hermes_agent_kanban_paused_jobs is gone, and with it
# the differential activation it recorded.
#
# test_every_scheduled_news_run_gets_a_distinct_dedup_slot DELETED: slot_stamp
# and interval_hours-keyed idempotency slotting lived only in
# kanban-enqueue-recurring.sh.j2, which is gone. A direct-cron job's identity
# is its OS-level cron schedule itself (reconcile_direct_cron.yml's
# checksum-marker create/remove), not a per-fire slot suffix, so two of its
# scheduled hours colliding on a slot key is not a class of bug that exists
# in the new design.
#
# ai-news and daily-innovation (and app-seeding) used to share the exact same
# `enabled: *cron_slack_gate` anchor. Paused 2026-10-02 (low value): each now
# ANDs its own capability flag (hermes_agent_ai_news_enabled /
# hermes_agent_daily_innovation_enabled, 140-work-supply-cards-b.yml, both
# default false) onto the same Slack-credential gate, so pausing one can never
# silently re-enable or disable a sibling.


def test_ai_news_and_daily_innovation_share_the_same_slack_gate_suffix() -> None:
    """Each job still gates on the same Slack-credential presence as the
    other direct-cron jobs — only the capability flag in front of it is now
    distinct per job (see the paused-by-default comment above)."""
    direct = {j["name"]: j for j in DEFAULTS["hermes_agent_direct_cron_jobs"]}
    ai_news = direct["{{ hermes_agent_ai_news_cron_name }}"]
    innovation = direct["{{ hermes_agent_daily_innovation_cron_name }}"]
    slack_gate_tokens = (
        "hermes_agent_slack_bot_token", "hermes_agent_slack_app_token", "hermes_agent_slack_home_channel",
    )
    for job in (ai_news, innovation):
        for token in slack_gate_tokens:
            assert token in job["enabled"]
    assert "hermes_agent_ai_news_enabled" in ai_news["enabled"]
    assert "hermes_agent_daily_innovation_enabled" in innovation["enabled"]
    assert "hermes_agent_wiki_enabled" in innovation["enabled"]


def test_ai_news_is_paused_by_default() -> None:
    """2026-10-02: low value relative to the rest of the fleet."""
    assert DEFAULTS["hermes_agent_ai_news_enabled"] is False


def test_the_news_schedule_matches_the_operators_day() -> None:
    """Four fixed times, not a round interval: before work, midday, just before
    sign-off, bedtime. Recorded as UTC because hermes_agent_timezone is UTC;
    these are the EDT (UTC-4) conversions the operator asked for."""
    assert DEFAULTS["hermes_agent_timezone"] == "UTC", (
        "the news schedule below is written in UTC; if the role timezone moves, "
        "these hours must be recomputed rather than inherited"
    )
    hours = sorted(
        int(h) for h in DEFAULTS["hermes_agent_ai_news_cron_schedule"].split()[1].split(",")
    )
    assert hours == [0, 12, 16, 19]


def test_the_innovation_card_reads_the_scouts_finds() -> None:
    """The operator's ask is suggestions informed by news — the innovation card
    is the proposal vehicle, so it must consult the scout's trail."""
    p = DEFAULTS["hermes_agent_daily_innovation_cron_prompt"]
    assert '"ai-news-last"' in p and "ai-news-interests.md" in p


def test_innovation_log_writes_use_the_locked_append_helper() -> None:
    p = DEFAULTS["hermes_agent_daily_innovation_cron_prompt"]
    assert "innovation-log-append.py" in p
    assert "{{ hermes_agent_hermes_home }}/scripts/innovation-log-append.py" in p
    assert "quoted here-document" in p
    assert "Never edit or rewrite the log directly" in p
    assert "if the helper fails, stop and report the failure" in p
    assert "Deploy the innovation-log append helper" in MAIN_TASKS
    assert MAIN_TASKS.index("Deploy the innovation-log append helper") < MAIN_TASKS.index(
        "Direct cron | Plan every job"
    )


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
