from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml
from ansible.plugins.filter.core import combine
from jinja2 import Environment, FileSystemLoader

from _group_vars import load_group_vars_all
from _role_files import role_default_subset, role_defaults, role_tasks, role_tasks_text, template_text
from _cron_pool_ceiling_shared import run_budget_seconds, wall_timeout_seconds


REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "hermes_agent"

_RENDER_CONTEXT: dict[str, Any] = {
    "hermes_agent_plugins_enabled": ["dryvist-guardrails", "hindsight"],
    "hermes_agent_guardrails_github_readonly_profiles": ["github-maint"],
    "ansible_managed": "managed",
    "hermes_agent_model": "hermes-default",
    "hermes_agent_locked_profile_model": "local-review-fixture",
    "hermes_agent_model_provider": "custom",
    "hermes_agent_model_shared_provider_name": "hermes-shared",
    "hermes_agent_model_shared_provider": "custom:hermes-shared",
    "hermes_agent_model_base_url": "https://llm.example.com/v1",
    "hermes_agent_web_backend": "ddgs",
    "hermes_agent_web_extract_backend": "",
    "hermes_agent_model_api_mode": "chat_completions",
    "hermes_agent_model_context_length": 65536,
    "hermes_agent_model_max_tokens": 8192,
    "hermes_agent_memory_provider": "hindsight",
    "hermes_agent_log_level": "DEBUG",
    "hermes_agent_max_turns": 90,
    "hermes_agent_cron_wall_timeout_seconds": wall_timeout_seconds(),
    "hermes_agent_run_budget_seconds": run_budget_seconds(),
    "hermes_agent_context_compression_enabled": True,
    "hermes_agent_context_compression_threshold": 0.75,
    "hermes_agent_compression_model": "hermes-default",
    "hermes_agent_kanban_goal_mode": True,
    "hermes_agent_kanban_goal_judge_model": "judge",
    "hermes_agent_kanban_goal_judge_timeout_seconds": 60,
    "hermes_agent_session_reset_at_hour": 4,
    "hermes_agent_session_reset_idle_minutes": 1440,
    "hermes_agent_session_auto_prune": True,
    "hermes_agent_session_retention_days": 90,
    "hermes_agent_mcp_tool_timeout_seconds": 180,
    "hermes_agent_docs_mcp_url": "https://mcp.example.com/docs",
    # Grep dials upstream directly, so use its public fixture URL.
    "hermes_agent_grep_mcp_url": "https://mcp.grep.app",
    "hermes_agent_vikunja_mcp_url": "https://mcp.example.com/vikunja",
    "hermes_agent_vikunja_bridge_token": "",
    "hermes_agent_nautobot_mcp_url": "https://mcp.example.com/nautobot",
    "hermes_agent_splunk_mcp_enabled": True,
    "hermes_agent_splunk_access": True,
    "hermes_agent_splunk_mcp_url": "https://mcp.example.com/splunk",
    "hermes_agent_docs_mcp_enabled": True,
    "hermes_agent_grep_mcp_enabled": True,
    "hermes_agent_vikunja_mcp_enabled": True,
    "hermes_agent_nautobot_mcp_enabled": False,
    "hermes_agent_timezone": "UTC",
}

_RENDER_CONTEXT.update(
    role_default_subset(
        ROLE_ROOT,
        "hermes_agent_browser_auto_local_for_private_urls",
        "hermes_agent_browser_args",
        "hermes_agent_browser_inactivity_timeout",
        "hermes_agent_chromium_executable",
    )
)


def _jinja_env() -> Environment:
    # A loader, so `{% include %}` in an env template resolves out of the
    # role's templates/ dir the way Ansible's own template action resolves it.
    env = Environment(autoescape=False, loader=FileSystemLoader(ROLE_ROOT / "templates"))
    env.filters["to_json"] = json.dumps
    env.filters["bool"] = bool
    # Ansible's own filter: a stand-in that ignored `recursive` hid a repeated key in locked profiles.
    env.filters["combine"] = combine
    env.filters["comment"] = lambda v: f"# {v}"
    # A stable test-only key derived from the full descriptor. Runtime uses the
    # dryvist.homelab filter to select these exact OpenBao fields.
    env.filters["dryvist.homelab.secret_path"] = lambda descriptor, form="field": json.dumps(
        {"form": form, **descriptor}, sort_keys=True
    )
    # Passthrough: this module isn't testing router-key selection (that's
    # test_profile_router_key_selection.py), just credential blanking, so a
    # missing bao_apps_secrets field should render blank here, not raise.
    env.filters["mandatory"] = lambda v, msg="": v
    return env


def _defaults() -> dict[str, Any]:
    return role_defaults(ROLE_ROOT)


def _managed_learning_render_context(memory_provider: str) -> dict[str, Any]:
    defaults = _defaults()
    return {
        "hermes_agent_skills_creation_nudge_interval": defaults[
            "hermes_agent_skills_creation_nudge_interval"
        ],
        "hermes_agent_skills_write_approval": defaults[
            "hermes_agent_skills_write_approval"
        ],
        "hermes_agent_memory_nudge_interval": int(
            _jinja_env()
            .from_string(str(defaults["hermes_agent_memory_nudge_interval"]))
            .render(hermes_agent_memory_provider=memory_provider)
        ),
        "hermes_agent_curator_enabled": defaults["hermes_agent_curator_enabled"],
    }


_RENDER_CONTEXT.update(
    _managed_learning_render_context(str(_RENDER_CONTEXT["hermes_agent_memory_provider"]))
)


def _group_vars_all() -> dict[str, Any]:
    """all.yml plus the tofu_data it derives ai_llm_concurrency from.

    ai_llm_concurrency is a Jinja expression over tofu_data.constants.serving
    (dryvist/tofu-proxmox's pipeline_constants.serving.llm_concurrency, published
    at playbook run time) rather than a bare int. tofu_data doesn't exist outside
    a real inventory load, so a fixture stands in here: 16, the max_num_seqs of
    the active vLLM profile. ai_llm_concurrency is pre-rendered against it so
    _effective's single-pass render below sees a resolved int.
    """
    group_vars = load_group_vars_all()
    group_vars["tofu_data"] = {"constants": {"serving": {"llm_concurrency": 16}}}
    group_vars["ai_llm_concurrency"] = (
        _jinja_env().from_string(str(group_vars["ai_llm_concurrency"])).render(**group_vars)
    )
    return group_vars


def _effective(key: str) -> int:
    """Resolve a defaults value that may derive from a group_vars constant.

    The caps below are Jinja expressions over ai_agent_default_concurrency
    (not ai_llm_concurrency) rather than bare ints, so comparing the raw YAML would assert the TEMPLATE TEXT and
    pass or fail for the wrong reason. Render it the way Ansible would and
    assert the value that actually reaches the config.
    """
    raw = _defaults()[key]
    if isinstance(raw, int):
        return raw
    rendered = _jinja_env().from_string(str(raw)).render(**_group_vars_all())
    return int(rendered)


def _profiles() -> list[dict[str, Any]]:
    gates = _group_vars_all()
    return [
        p for p in _defaults()["hermes_agent_profiles"]
        if not p.get("feature_gate") or gates.get(p["feature_gate"], False)
    ]


def _regular_profiles() -> list[dict[str, Any]]:
    """Enabled profiles with the regular config shape; test_locked_profile_contract.py owns the locked shape."""
    return [p for p in _profiles() if not p.get("locked", False)]


# Cron jobs select their store through HERMES_HOME; Kanban workers use assignee.


def test_profile_env_lists_never_grant_a_forbidden_credential_section() -> None:
    # Each profile's Must-NOT list, encoded as forbidden .env sections
    # (roles/hermes_agent/README.md "Operating profiles" table).
    forbidden_sections = {
        "splunk-admin": {"zammad", "github"},
        "homelab-admin": {"splunk", "github"},
        "github-maint": {"splunk", "zammad"},
        "zammad-ops": {"splunk", "github", "homeassistant"},
    }
    for profile in _profiles():
        forbidden = forbidden_sections.get(profile["name"], set())
        granted = set(profile.get("env", []))
        overlap = granted & forbidden
        assert not overlap, (
            f"profile {profile['name']!r} env list {sorted(granted)} grants "
            f"forbidden section(s) {sorted(overlap)}"
        )


def test_profile_mcp_lists_never_grant_a_forbidden_server() -> None:
    forbidden_mcp = {
        "splunk-admin": {"codex", "context7", "vikunja", "nautobot"},
        "homelab-admin": {"splunk", "codex", "context7", "vikunja"},
        "github-maint": {"splunk", "codex", "context7", "vikunja", "nautobot"},
        "zammad-ops": {"splunk", "codex", "context7", "vikunja", "nautobot"},
    }
    for profile in _profiles():
        forbidden = forbidden_mcp.get(profile["name"], set())
        granted = set(profile["mcp"])
        overlap = granted & forbidden
        assert not overlap, (
            f"profile {profile['name']!r} mcp list {sorted(granted)} grants "
            f"forbidden server(s) {sorted(overlap)}"
        )


def test_profile_skill_lists_never_grant_a_forbidden_skill() -> None:
    forbidden_skills = {
        "splunk-admin": {"dryvist/github-issues", "dryvist/zammad-incidents", "dryvist/docs-pr"},
        "homelab-admin": {"dryvist/splunk-monitor", "dryvist/github-issues", "dryvist/docs-pr"},
        # docs-pr is the SIGNED-COMMIT path — a read-only profile must never
        # carry it, and that is the one GitHub skill github-maint is denied.
        "github-maint": {"dryvist/splunk-monitor", "dryvist/zammad-incidents", "dryvist/docs-pr"},
        "zammad-ops": {"dryvist/splunk-monitor", "dryvist/github-issues", "dryvist/docs-pr"},
    }
    for profile in _profiles():
        forbidden = forbidden_skills.get(profile["name"], set())
        granted = set(profile.get("skills", []))
        overlap = granted & forbidden
        assert not overlap, (
            f"profile {profile['name']!r} skill list {sorted(granted)} grants "
            f"forbidden skill(s) {sorted(overlap)}"
        )


def test_kanban_caps_use_the_shared_agent_concurrency() -> None:
    assert _group_vars_all()["ai_agent_default_concurrency"] == 8
    assert _effective("hermes_agent_kanban_max_in_progress") == 8
    assert _effective("hermes_agent_kanban_max_in_progress_per_profile") == 8
    assert _effective("hermes_agent_api_max_concurrent_runs") == 8


def test_hermes_gateway_renders_agent_api_cap_as_eight() -> None:
    template = template_text(ROLE_ROOT, "config.yaml.j2")
    # The template's own live line, not a copy of it: a commented-out or
    # renamed line leaves nothing to render and fails here.
    lines = [
        candidate.strip()
        for candidate in template.splitlines()
        if candidate.strip().startswith("max_concurrent_runs:")
    ]
    assert len(lines) == 1, "config.yaml.j2 needs exactly one live max_concurrent_runs line"

    context = {**_group_vars_all(), **_defaults()}
    context["hermes_agent_api_max_concurrent_runs"] = _effective(
        "hermes_agent_api_max_concurrent_runs"
    )
    rendered = _jinja_env().from_string(lines[0]).render(**context)
    assert yaml.safe_load(rendered) == {"max_concurrent_runs": 8}


def test_profiles_tasks_are_wired_before_the_direct_cron_reconcile() -> None:
    """Native-cron reframe (18/18): there is no Kanban card left whose
    `assignee` needs a profile to exist first — direct-cron jobs carry no
    assignee field at all (see the PR's gap report). Profiles still need to be
    wired before the direct-cron reconcile loop runs, since some of its
    prompts reference profile-scoped skills."""
    tasks = role_tasks_text(ROLE_ROOT)
    profiles_idx = tasks.index("Reconcile named Hermes operating profiles")
    direct_idx = tasks.index("Reconcile the agentic direct-deliver digest crons")
    assert profiles_idx < direct_idx


def test_llm_wiki_skill_is_materializable_into_any_profile_that_opts_in() -> None:
    # research/llm-wiki ships from hermes_agent_install_dir, not the dryvist
    # bundle the scoped-skills loop copies from, so it needs its own copy task
    # or a profile naming it would silently get no skill. Gated on
    # hermes_agent_wiki_enabled like the default profile's copy.
    profiles_tasks = (ROLE_ROOT / "tasks" / "profiles.yml").read_text()
    assert "Materialize the llm-wiki skill for profile" in profiles_tasks
    assert "{{ hermes_agent_install_dir }}/optional-skills/research/llm-wiki" in profiles_tasks
    assert (
        "- hermes_agent_wiki_enabled | bool and 'research/llm-wiki' in (item.skills | default([]))"
        in profiles_tasks
    )


def test_github_maint_cron_runs_in_its_own_profile_behind_the_read_token() -> None:
    """The job's read-only property comes from WHERE it runs, not its prompt.

    Two things carry it: the job must point HERMES_HOME at the github-maint
    profile (whose .env holds the read-only token and blanks everything else),
    and it must stay disabled until that token is actually seeded. Drop either
    and the job silently becomes an ordinary default-profile job.
    """
    defaults = _defaults()
    jobs = {
        entry["name"]: entry for entry in defaults["hermes_agent_direct_cron_jobs"]
    }
    entry = jobs["{{ hermes_agent_github_maint_cron_name }}"]

    assert entry["hermes_home"].endswith("/profiles/github-maint")
    assert "hermes_agent_github_read_token | length > 0" in entry["enabled"]
    assert "hermes_agent_github_issues_pat" not in entry["enabled"]
    assert defaults["hermes_agent_github_read_token"] == ""

    # Least-shared tier: the read token belongs in one profile's .env, not in
    # the default profile's .env.
    default_env = template_text(ROLE_ROOT, "hermes-env.j2")
    assert "hermes_agent_github_read_token" not in default_env


def test_default_profile_has_no_static_write_github_token() -> None:
    defaults = _defaults()
    default_env = template_text(ROLE_ROOT, "hermes-env.j2")
    group_vars = "".join(
        path.read_text()
        for path in sorted((REPO_ROOT / "inventory" / "group_vars" / "hermes_agent_group").glob("*.yml"))
    )

    assert "hermes_agent_github_issues_pat" not in defaults
    assert "hermes_agent_github_issues_pat" not in group_vars
    assert not any(line.startswith("GH_PAT_WRITE_PROJECT_ISSUES=") for line in default_env.splitlines())


def test_default_issue_crons_use_the_short_lived_github_identity() -> None:
    jobs = {entry["name"]: entry for entry in _defaults()["hermes_agent_direct_cron_jobs"]}
    for name in (
        "{{ hermes_agent_bot_pr_triage_cron_name }}",
        "{{ hermes_agent_promotion_drift_cron_name }}",
        "{{ hermes_agent_docs_study_cron_name }}",
        "{{ hermes_agent_secrets_audit_cron_name }}",
        "{{ hermes_agent_daily_innovation_cron_name }}",
        "{{ hermes_agent_app_seeding_cron_name }}",
    ):
        job = jobs[name]
        assert job["skill"] == "hermes_agent/github-issues-api"
        assert "hermes_agent_github_identity_enabled | bool" in job["enabled"]

    skill_task = next(
        task for task in role_tasks(ROLE_ROOT)
        if task["name"] == "Deploy the Hermes GitHub issue API skill"
    )
    copy = skill_task["ansible.builtin.copy"]
    assert copy["src"] == "github-issues-api/"
    assert copy["dest"].endswith("/skills/hermes_agent/github-issues-api/")
    skill = (ROLE_ROOT / "files" / "github-issues-api" / "SKILL.md").read_text()
    assert "HERMES_GH_TOKEN_SET=author" in skill


def test_no_profile_gets_a_standalone_cron_tick() -> None:
    """The gateway ticks every profile home and delivers a satellite's Slack
    output through the primary's profile route. A standalone per-profile
    `hermes cron tick` has no adapters and drops that output, so the role
    installs none and removes any left from earlier converges, for every
    profile in hermes_agent_profiles.
    """
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "cron_reconcile.yml").read_text())
    ticks = [
        t for t in tasks
        if "hermes-cron-tick-" in str(t.get("ansible.builtin.cron", {}).get("name", ""))
    ]
    assert len(ticks) == 1
    assert ticks[0]["ansible.builtin.cron"]["state"] == "absent"
    assert "job" not in ticks[0]["ansible.builtin.cron"]
    assert ticks[0]["loop"] == "{{ hermes_agent_profiles | map(attribute='name') | list }}"
    assert "when" not in ticks[0]
    assert "{{ hermes_agent_bin }} cron tick" not in role_tasks_text(ROLE_ROOT)
