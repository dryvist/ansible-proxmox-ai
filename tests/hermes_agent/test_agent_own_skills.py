from __future__ import annotations

from pathlib import Path

import yaml

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def test_only_the_controller_handles_the_read_token() -> None:
    """The guest receives skill files only: every task that touches the token runs hidden on the controller."""
    deploy = yaml.safe_load((ROLE_ROOT / "tasks" / "agent_skills.yml").read_text())[1]
    fetch, copy = deploy["block"]
    with_token = [t for t in fetch["block"] if "BAO_TOKEN" in str(t) or "_hermes_agent_skills_mint" in str(t)]

    assert fetch["delegate_to"] == "localhost"
    assert len(with_token) == 2
    assert all(t["no_log"] is True for t in with_token)
    assert "_hermes_agent_skills_mint" not in str(copy) + str(deploy["always"])


def test_sections_that_name_an_own_skill_use_the_deployed_category() -> None:
    """A digest section finds its skill only in the folder the role deploys to."""
    table = yaml.safe_load((ROLE_ROOT / "defaults" / "main" / "00-agent-capabilities.yml").read_text())
    jarvis = table["hermes_agent_capabilities_by_identity"]["jarvis"]

    assert all(f"skill {jarvis['own_skills_category']}/" in s for s in jarvis["digest_sections"])
