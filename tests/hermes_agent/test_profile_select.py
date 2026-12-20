from __future__ import annotations

import ast
from pathlib import Path
import re
from typing import Any

import yaml
from jinja2 import Environment

from _role_files import _task_items, include_file, role_defaults, role_defaults_text, task_tags


REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "hermes_agent"
TASKS_ROOT = ROLE_ROOT / "tasks"
FULL_PROFILE_LIST = re.compile(r"(?<![\w])hermes_agent_profiles(?![\w])")


def _defaults() -> dict[str, Any]:
    return role_defaults(ROLE_ROOT)


def _tagged_tasks(
    filename: str,
    inherited: frozenset[str] = frozenset(),
    parents: tuple[str, ...] = (),
):
    assert filename not in parents, f"task import cycle: {(*parents, filename)}"
    tasks = yaml.safe_load((TASKS_ROOT / filename).read_text()) or []
    for task in _task_items(tasks):
        tags = inherited | frozenset(task_tags(task))
        target = include_file(task, "ansible.builtin.import_tasks")
        include_key = "ansible.builtin.import_tasks"
        if target is None:
            target = include_file(task, "ansible.builtin.include_tasks")
            include_key = "ansible.builtin.include_tasks"
        if isinstance(target, str) and target.endswith(".yml"):
            include = task.get(include_key)
            apply_tags = ()
            if isinstance(include, dict):
                apply_tags = task_tags(include.get("apply", {}))
            # An include's own loop runs the whole included file once per item.
            yield filename, task, tags
            yield from _tagged_tasks(
                target,
                tags | frozenset(apply_tags),
                (*parents, filename),
            )
            continue
        yield filename, task, tags


def _selected_profile_names(selection: list[str]) -> list[str]:
    expression = _defaults()["hermes_agent_profiles_selected"].strip()
    assert expression.startswith("{{") and expression.endswith("}}")
    compiled = Environment().compile_expression(expression[2:-2].strip())
    selected = compiled(
        hermes_agent_profiles=_defaults()["hermes_agent_profiles"],
        hermes_agent_profile_select=selection,
    )
    return [profile["name"] for profile in selected]


def test_profile_select_defaults_to_all_and_filters_one_profile() -> None:
    defaults = _defaults()
    profiles = defaults["hermes_agent_profiles"]

    assert defaults["hermes_agent_profile_select"] == []
    assert "Empty means every profile; a list of names deploys only those profiles." in (
        role_defaults_text(ROLE_ROOT)
    )
    assert _selected_profile_names(["youtrack-clerk"]) == ["youtrack-clerk"]
    assert _selected_profile_names([]) == [profile["name"] for profile in profiles]


def test_feature_gated_profiles_wait_for_a_nonempty_router_key() -> None:
    main = yaml.safe_load((TASKS_ROOT / "main.yml").read_text())
    gate = next(
        task
        for task in main
        if task.get("name") == "Keep key-gated profiles off until their router key is fetched"
    )
    expression = gate["vars"]["_gated_off"]
    enabled = {
        "llm_router_hermes_tracker_reporter_key_enabled": True,
        "llm_router_hermes_zammad_ops_key_enabled": True,
    }
    env = Environment()
    env.filters["bool"] = bool
    env.globals["lookup"] = lambda _kind, name, default=False: enabled.get(name, default)
    template = env.from_string(expression)
    missing = ast.literal_eval(
        template.render(hermes_agent_profiles=_defaults()["hermes_agent_profiles"], bao_apps_secrets={})
    )
    seeded = ast.literal_eval(
        template.render(
            hermes_agent_profiles=_defaults()["hermes_agent_profiles"],
            bao_apps_secrets={
                "hermes_tracker_reporter_llm_router_key": "tracker-key",
                "hermes_zammad_ops_llm_router_key": "zammad-key",
            },
        )
    )
    assert {"tracker-reporter", "zammad-ops"}.issubset(missing)
    assert "tracker-reporter" not in seeded
    assert "zammad-ops" not in seeded


def _render_default(name: str, **context: Any) -> Any:
    expression = _defaults()[name].strip()
    env = Environment()
    env.filters["regex_replace"] = lambda value, pattern, replacement: re.sub(pattern, replacement, value)
    return env.compile_expression(expression[2:-2].strip())(**context)


def test_plugin_deploy_follows_the_profile_selection() -> None:
    home = "/var/lib/hermes"
    homes = [home, f"{home}/profiles/homelab-admin", f"{home}/profiles/eval"]
    plugins = [{"name": "dryvist-guardrails"}]

    def selected(selection: list[str]) -> tuple[list[str], list[dict[str, str]]]:
        chosen = list(_render_default(
            "hermes_agent_plugin_homes_selected",
            hermes_agent_plugin_homes=homes,
            hermes_agent_profile_select=selection,
            hermes_agent_hermes_home=home,
        ))
        return chosen, list(_render_default(
            "hermes_agent_plugins_selected",
            hermes_agent_plugins=plugins,
            hermes_agent_plugin_homes_selected=chosen,
        ))

    assert selected([]) == (homes, plugins)
    assert selected(["eval"]) == ([f"{home}/profiles/eval"], plugins)
    # A locked profile has no plugin home, so selecting only it deploys no plugin anywhere.
    assert selected(["youtrack-clerk"]) == ([], [])
    install_plugins = (TASKS_ROOT / "install_plugins.yml").read_text()
    assert 'hermes_runtime_plugins: "{{ hermes_agent_plugins_selected }}"' in install_plugins
    assert 'hermes_runtime_plugin_homes: "{{ hermes_agent_plugin_homes_selected }}"' in install_plugins


def test_profile_env_loops_use_the_selected_profiles_or_documented_exceptions() -> None:
    allowed_full_profile_loops = {
        ("finalize.yml", "Stat the profile input files the gateway serves"),
        ("verify_base_and_memory.yml", "Read every deployed SOUL.md and config.yaml"),
        # The guard record is rewritten from this list, so it must keep every profile's checksums.
        ("source_guard_check.yml", "Add every named profile writer to the source guard"),
        # The Nous identity purge is an operator policy applied to every stored profile.
        ("nous_identity_purge.yml", "Log out the Nous provider for each Hermes profile"),
        ("nous_identity_purge.yml", "Remove a stored Nous guest through Hermes for each profile"),
        ("nous_identity_purge.yml", "Read each Hermes profile and shared Nous state after cleanup"),
    }
    full_profile_loops: set[tuple[str, str]] = set()
    for filename, task, tags in _tagged_tasks("main.yml"):
        if "hermes_profiles_env" not in tags and "always" not in tags:
            continue
        loop = task.get("loop", "")
        if isinstance(loop, str) and FULL_PROFILE_LIST.search(loop):
            full_profile_loops.add((filename, task.get("name", "<unnamed>")))

    assert full_profile_loops == allowed_full_profile_loops

    soul_tasks = yaml.safe_load((TASKS_ROOT / "fetch_profile_souls.yml").read_text())
    profile_soul_selection = next(
        task
        for task in soul_tasks
        if task.get("name") == "Select the prompt-pack souls the configured profiles use"
    )
    assert "hermes_agent_profiles_selected" in profile_soul_selection["ansible.builtin.set_fact"][
        "hermes_agent_profile_soul_files"
    ]
    assert "hermes_agent_profiles |" not in profile_soul_selection["ansible.builtin.set_fact"][
        "hermes_agent_profile_soul_files"
    ]
