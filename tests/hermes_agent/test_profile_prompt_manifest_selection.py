from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
PROFILE_SOUL = "vikunja-clerk.soul.md"


def _task(tasks: list[dict], name: str) -> dict:
    return next(task for task in tasks if task.get("name") == name)


def _render(expression: str, variables: dict) -> object:
    return Templar(loader=DataLoader(), variables=variables).template(
        trust_as_template(expression)
    )


@pytest.mark.parametrize(
    "manifest_path",
    [
        "agents/hermes/vikunja-clerk.prompt.md",
        "agents/hermes/vikunja-clerk.soul.md",
    ],
)
def test_profile_soul_resolves_manifest_path_by_agent_name(manifest_path: str) -> None:
    tasks = yaml.safe_load((ROLE / "tasks" / "fetch_profile_souls.yml").read_text())
    profile = {"soul_standalone_file": PROFILE_SOUL}
    entry = {
        "name": "vikunja-clerk",
        "path": manifest_path,
        "sha256": "manifest-checksum",
    }

    candidates = _render(
        _task(tasks, "Select the prompt-pack souls the configured profiles use")
        ["ansible.builtin.set_fact"]["hermes_agent_profile_soul_files"],
        {"hermes_agent_profiles_selected": [profile]},
    )
    assert candidates == [PROFILE_SOUL]

    mapping_task = _task(tasks, "Map profile souls to manifest entries by agent name")
    variables = {
        "hermes_agent_profile_soul_manifest_entries": [entry],
        "hermes_agent_profile_prompt_manifest_by_soul": {},
        "item": PROFILE_SOUL,
    }
    matched_entries = _render(
        mapping_task["vars"]["hermes_agent_profile_soul_entries_for_profile"],
        variables,
    )
    variables["hermes_agent_profile_soul_entries_for_profile"] = matched_entries
    by_soul = _render(
        mapping_task["ansible.builtin.set_fact"][
            "hermes_agent_profile_prompt_manifest_by_soul"
        ],
        variables,
    )
    assert by_soul == {PROFILE_SOUL: entry}

    soul_files = _render(
        _task(tasks, "Keep profile soul keys resolved by the manifest")[
            "ansible.builtin.set_fact"
        ]["hermes_agent_profile_soul_files"],
        {"hermes_agent_profile_prompt_manifest_by_soul": by_soul},
    )
    read_paths = _render(
        _task(tasks, "Keep all verified file paths to read")["ansible.builtin.set_fact"][
            "hermes_agent_profile_soul_read_paths"
        ],
        {
            "hermes_agent_profile_soul_base_entry": {"path": "agents/hermes/base.md"},
            "hermes_agent_profile_soul_files": soul_files,
            "hermes_agent_profile_prompt_manifest_by_soul": by_soul,
            "hermes_agent_shared_a2a_catalog_path": "agents/hermes/agent-hierarchy.md",
        },
    )

    assert soul_files == [PROFILE_SOUL]
    assert read_paths == [
        "agents/hermes/base.md",
        manifest_path,
        "agents/hermes/agent-hierarchy.md",
    ]
