"""YouTrack account tiers use router-only, gated int-zone token leaves."""

from __future__ import annotations

from pathlib import Path

import yaml
from jinja2.nativetypes import NativeEnvironment


REPO_ROOT = Path(__file__).resolve().parents[2]


def _yaml(path: str) -> dict:
    return yaml.safe_load((REPO_ROOT / path).read_text(encoding="utf-8"))


def test_clerk_and_eval_tiers_share_the_youtrack_write_tools() -> None:
    defaults = _yaml("roles/llm_router/defaults/main/81-app-agents.yml")
    tiers = {row["id"]: row for row in defaults["llm_router_app_agent_tiers"]}

    shared = tiers["youtrack-write"]
    for tier_id, field in (
        ("youtrack-clerk-write", "YOUTRACK_YOUTRACK_CLERK_RW_API_TOKEN"),
        ("youtrack-eval-write", "YOUTRACK_YOUTRACK_EVAL_RW_API_TOKEN"),
    ):
        tier = tiers[tier_id]
        assert tier["app"] == "youtrack"
        assert tier["tier"] == "write"
        assert tier["token_field"] == field
        assert tier["allowed_tools"] == shared["allowed_tools"]


def test_youtrack_int_leaves_are_individually_off_and_router_scoped() -> None:
    core = _yaml("inventory/group_vars/all/04-youtrack-agent-tiers.yml")
    identities = _yaml("inventory/group_vars/all/openbao_secrets/10-domains-identities.yml")
    roster = _yaml("inventory/group_vars/all/openbao_secrets/11-roster-domains.yml")
    domains = {
        domain["name"]: domain
        for domain in identities["_openbao_secrets_static_domains_identities"]
    }
    group_map = NativeEnvironment().from_string(
        roster["openbao_secrets_domain_groups"]
    ).render(
        ai_agents={},
        openbao_secrets_agent_extra_paths={},
        openbao_secrets_extra_path_identities=[],
    )

    expected = {
        "youtrack-clerk-write": (
            "youtrack/youtrack-clerk/rw",
            "llm_router_youtrack_clerk_write_tier_enabled",
        ),
        "youtrack-eval-write": (
            "youtrack/youtrack-eval/rw",
            "llm_router_youtrack_eval_write_tier_enabled",
        ),
    }
    for tier_id, (path, flag) in expected.items():
        domain_name = f"app-agent-{tier_id}"
        assert core[flag] is False
        [leaf] = domains[domain_name]["paths"]
        assert leaf == {
            "mount": "int",
            "path": path,
            "optional": True,
            "enabled": f"{{{{ {flag} | default(false) | bool }}}}",
        }
        assert group_map[domain_name] == ["llm_router_group"]
