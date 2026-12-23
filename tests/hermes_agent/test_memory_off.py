"""Hindsight owns memory; built-in stores are off and old files move aside.

Every config this role renders turns both built-in switches off, including
isolated research identities waiting for Hindsight access. A local MEMORY.md or
USER.md an older deploy left behind is the agent's own writing, so it moves into
retired-memory/<profile>/ instead of being deleted.

Runs bare (``python3 tests/hermes_agent/test_memory_off.py``) or under pytest.
"""

from __future__ import annotations

import json
import re

import yaml
from jinja2.nativetypes import NativeEnvironment

from test_context_limits import _render
from test_eval_profile_contract import _render_config
from test_profile_contract import ROLE_ROOT, _defaults, _jinja_env

SWITCHES_OFF = {"memory_enabled": False, "user_profile_enabled": False}
MEMORY_FILE_NAMES = ("MEMORY.md", "USER.md")


def _profile(name: str) -> dict:
    return next(p for p in _defaults()["hermes_agent_profiles"] if p["name"] == name)


def _profile_memory(profile: dict, provider: str) -> dict:
    return _render_config(profile, provider)["memory"]


def _unlocked_nudge(provider: str) -> dict:
    """An unlocked profile also carries the memory nudge: off under an external
    provider, every 10 turns with the built-in one."""
    return {"nudge_interval": 0 if provider == "hindsight" else 10}


def test_youtrack_clerk_disables_external_memory() -> None:
    profile = _profile("youtrack-clerk")
    assert profile["memory_enabled"] is False
    memory = _profile_memory(profile, "hindsight")
    assert memory == {"provider": "builtin", **SWITCHES_OFF}


def test_another_locked_profile_keeps_external_memory_by_default() -> None:
    """The default keeps a banked locked profile on the fleet provider."""
    memory = _profile_memory(_profile("vikunja-triage"), "hindsight")
    assert memory == {"provider": "hindsight", **SWITCHES_OFF}


def test_a_locked_profile_without_a_bank_stays_builtin() -> None:
    memory = _profile_memory(_profile("semaphore-converge"), "hindsight")
    assert memory == {"provider": "builtin", **SWITCHES_OFF}


def test_external_memory_does_not_enable_builtin_file_memory() -> None:
    memory = _profile_memory({**_profile("splunk-admin"), "memory_enabled": True}, "hindsight")
    assert memory == {"provider": "hindsight", **SWITCHES_OFF, **_unlocked_nudge("hindsight")}


def test_with_the_memory_service_off_any_profile_renders_builtin() -> None:
    memory = _profile_memory(_profile("splunk-admin"), "builtin")
    assert memory == {"provider": "builtin", **SWITCHES_OFF, **_unlocked_nudge("builtin")}


def _identity_config_memory(
    identity: str, *, isolated: bool = False, research: bool = False,
    provider: str | None = None,
) -> dict:
    """The default profile's config.yaml memory block, per branch.

    The explicit posture selects the isolated branch, and the memory provider
    is pre-resolved the way Ansible would.
    """
    defaults = _defaults()
    env = NativeEnvironment()
    env.filters["bool"] = bool
    if provider is None:
        provider = env.from_string(defaults["hermes_agent_memory_provider"]).render(
            hermes_agent_is_isolated=isolated, hindsight_service_enabled=True
        )
    nudge = env.from_string(defaults["hermes_agent_memory_nudge_interval"]).render(
        hermes_agent_memory_provider=provider
    )
    _, parsed = _render(
        "config.yaml.j2", {},
        hermes_agent_id=identity,
        hermes_agent_isolated=isolated,
        hermes_agent_pepper_research_enabled=research,
        hermes_agent_memory_provider=provider,
        hermes_agent_memory_nudge_interval=nudge,
        hermes_agent_kanban_goal_mode=identity != "pepper",
        hermes_agent_api_server_key="fixture", hermes_agent_slack_bot_token="fixture",
        hermes_agent_api_max_concurrent_runs=1,
        hermes_agent_api_server_toolsets=defaults["hermes_agent_api_server_toolsets"],
        hermes_agent_cron_toolsets=defaults["hermes_agent_api_server_toolsets"],
        hermes_agent_slack_toolsets=defaults["hermes_agent_api_server_toolsets"] + ["clarify", "messaging"],
        hermes_agent_kanban_orchestrator_profile=defaults["hermes_agent_kanban_orchestrator_profile"],
        hermes_agent_plugins_enabled=[],
        hermes_agent_kanban_goal_judge_model="fixture-judge",
    )
    return parsed["memory"]


def test_every_default_config_branch_sets_its_built_in_switches() -> None:
    fleet = _identity_config_memory("hermes")
    assert fleet == {"provider": "hindsight", "nudge_interval": 0, **SWITCHES_OFF}

    pepper = _identity_config_memory("pepper", isolated=True)
    assert pepper == {"nudge_interval": 10, **SWITCHES_OFF}

    for identity in ("pepper", "another-isolated-agent"):
        research = _identity_config_memory(identity, isolated=True, research=True)
        assert research == {"nudge_interval": 10, **SWITCHES_OFF}, identity


def test_authorized_hindsight_config_uses_each_agents_own_bank() -> None:
    """Fixture access exercises the isolated render without opening its default gate."""
    defaults = _defaults()
    env = _jinja_env()
    for identity, isolated in (("hermes", False), ("pepper", True)):
        bank_id = env.from_string(defaults["hermes_agent_memory_bank_id"]).render(
            hermes_agent_id=identity, hermes_agent_is_isolated=isolated
        )
        config_bank_id = env.from_string(defaults["hermes_agent_hindsight_config_bank_id"]).render(
            hermes_agent_memory_gateway_key="", hermes_agent_memory_bank_id=bank_id
        )
        hindsight = json.loads(env.get_template("hindsight-config.json.j2").render(
            ansible_managed="managed",
            hermes_agent_memory_mode="local_external",
            hermes_agent_hindsight_config_api_url="https://hindsight.example.test",
            hermes_agent_hindsight_config_api_key="fixture-hindsight-key",
            hermes_agent_hindsight_config_bank_id=config_bank_id,
        ))
        memory = _identity_config_memory(
            identity, isolated=isolated, research=isolated, provider="hindsight"
        )
        assert hindsight["bank_id"] == identity
        assert memory == {"provider": "hindsight", "nudge_interval": 0, **SWITCHES_OFF}


def test_isolated_provider_stays_gated_without_its_own_access() -> None:
    env = NativeEnvironment()
    env.filters["bool"] = bool
    provider_default = env.from_string(_defaults()["hermes_agent_memory_provider"])
    for service_enabled in (False, True):
        for isolated in (False, True):
            provider = provider_default.render(
                hermes_agent_is_isolated=isolated, hindsight_service_enabled=service_enabled
            )
            assert provider == ("" if isolated else "hindsight")
    memory = _identity_config_memory("pepper", isolated=True, research=True)
    assert "provider" not in memory
    assert all(memory[key] is False for key in SWITCHES_OFF)


def test_no_template_turns_a_built_in_memory_switch_on() -> None:
    offenders = []
    for path in sorted(ROLE_ROOT.glob("templates/*.j2")):
        text = path.read_text()
        offenders += [
            f"{path.relative_to(ROLE_ROOT)}: {line.strip()}"
            for line in text.splitlines()
            if re.search(r"\b(memory_enabled|user_profile_enabled): true\b", line)
        ]
    assert not offenders, "\n".join(offenders)


def test_the_retire_step_finds_both_memory_files_and_never_deletes_one() -> None:
    source = (ROLE_ROOT / "tasks" / "retire_memory_files.yml").read_text()
    tasks = yaml.safe_load(source)
    stat = next(t for t in tasks if t.get("ansible.builtin.stat"))
    assert stat["loop"] == list(MEMORY_FILE_NAMES)

    for task in tasks:
        command = task.get("ansible.builtin.command") or {}
        if command:
            argv = command.get("argv") or [command.get("cmd", "")]
            assert argv[0] == "mv", f"{task['name']} must move, not delete"
        file_module = task.get("ansible.builtin.file") or {}
        assert file_module.get("state") != "absent", task["name"]

    assert "rm " not in source.replace("memory", "")
    assert "state: absent" not in source


def test_the_retire_move_is_check_mode_guarded_and_dated() -> None:
    source = (ROLE_ROOT / "tasks" / "retire_memory_files.yml").read_text()
    move = next(
        t for t in yaml.safe_load(source)
        if (t.get("ansible.builtin.command") or {}).get("argv", [""])[0] == "mv"
    )
    assert move["when"] == "not ansible_check_mode"
    assert move["loop"] == "{{ hermes_agent_retire_memory_found }}"
    # A UTC date in the retired name, plus the -1, -2, ... collision suffix.
    assert "now(utc=true, fmt='%Y%m%d')" in source
    assert "namesakes | length" in source


def test_the_retire_step_is_included_once_for_the_default_and_once_per_profile() -> None:
    content = (ROLE_ROOT / "tasks" / "config_and_content.yml").read_text()
    assert content.count("ansible.builtin.include_tasks: retire_memory_files.yml") == 1
    assert 'hermes_agent_retire_memory_dir: "{{ hermes_agent_hermes_home }}"' in content
    assert 'hermes_agent_retire_memory_label: default' in content

    profiles = (ROLE_ROOT / "tasks" / "profiles.yml").read_text()
    assert profiles.count("ansible.builtin.include_tasks: retire_memory_files.yml") == 1
    assert 'hermes_agent_retire_memory_dir: "{{ hermes_agent_hermes_home }}/profiles/{{ item.name }}"' in profiles
    assert 'hermes_agent_retire_memory_label: "{{ item.name }}"' in profiles


def test_the_retire_destination_is_the_profile_memory_folder() -> None:
    source = (ROLE_ROOT / "tasks" / "retire_memory_files.yml").read_text()
    assert "{{ hermes_agent_retire_memory_dir }}/{{ hermes_agent_retire_memory_file }}" in source
    assert "{{ hermes_agent_hermes_home }}/retired-memory/{{ hermes_agent_retire_memory_label }}" in source
    # The service user owns the retired copies.
    assert 'owner: "{{ hermes_agent_user }}"' in source


def test_the_retire_loops_never_reuse_the_callers_loop_variable() -> None:
    """profiles.yml includes the retire step from a loop over profile rows named
    ``item``, and the include's vars render late: an inner ``item`` would replace
    the profile row in ``profiles/{{ item.name }}``."""
    source = (ROLE_ROOT / "tasks" / "retire_memory_files.yml").read_text()
    looped = [t for t in yaml.safe_load(source) if "loop" in t]
    assert len(looped) == 2
    assert all(t["loop_control"]["loop_var"] == "hermes_agent_retire_memory_file" for t in looped)
    assert not re.search(r"\bitem\b", source)


def test_the_operator_profile_seed_is_off_with_built_in_memory() -> None:
    """A seeded USER.md has no reader with the switches off, and a seed that
    stayed on would be written and moved aside again on every converge."""
    assert _defaults()["hermes_agent_seed_user_profile"] is False


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
