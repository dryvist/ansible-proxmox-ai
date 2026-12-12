from __future__ import annotations

import glob
import re
import shutil
from pathlib import Path
from typing import Any

import yaml
from jinja2 import Environment

from _role_files import REPO_ROOT
from test_profile_contract import ROLE_ROOT, _defaults, _jinja_env, _profiles

SOUL_BASE = "Verified shared base."


def test_profile_soul_addendum_sources_are_declared_in_profile_data() -> None:
    profiles = {profile["name"]: profile for profile in _profiles()}
    bundle_names = {"github-maint", "homelab-admin", "splunk-admin"}

    assert {
        name for name, profile in profiles.items() if profile.get("soul_addendum_bundle")
    } == bundle_names
    assert all("soul_addendum_file" not in profiles[name] for name in bundle_names)
    assert profiles["orchestrator"]["soul_addendum_file"] == "soul-orchestrator.md.j2"
    assert profiles["orchestrator"]["soul_addendum_bundle_extra_file"] == "kanban-lifecycle.md"
    assert all(
        "soul_addendum_bundle_extra_file" not in profiles[name]
        for name in bundle_names
    )


def test_tracker_clerk_soul_is_the_verified_prompt_pack_text(tmp_path: Path) -> None:
    profile = next(p for p in _defaults()["hermes_agent_profiles"] if p["name"] == "vikunja-clerk")
    section = "Shared agent hierarchy."

    rendered = _render_profile_soul(
        profile,
        _fake_soul_bundle(tmp_path),
        hermes_agent_profile_soul_content={
            "vikunja-clerk.soul.md": f"Verified pack soul.\n\n{section}"
        },
        hermes_agent_shared_a2a_section=section,
    )

    assert rendered == f"{SOUL_BASE}\n\nVerified pack soul.\n\n{section}"
    assert rendered.count(section) == 1


def test_unlocked_profiles_get_shared_a2a_after_base_before_profile_text(tmp_path: Path) -> None:
    section = "Shared A2A routing include."
    expected_prefix = f"{SOUL_BASE}\n\n{section}"
    bundle_path = _fake_soul_bundle(tmp_path)
    pack_souls = {
        profile["soul_standalone_file"]: "Verified pack soul."
        for profile in _defaults()["hermes_agent_profiles"]
        if profile.get("soul_standalone_file", "").endswith(".soul.md")
    }
    composition = _defaults()["hermes_agent_soul_composition"]
    rendered = {}

    for profile in _profiles():
        soul = _render_profile_soul(
            profile,
            bundle_path,
            hermes_agent_profile_soul_content=pack_souls,
            hermes_agent_shared_a2a_section=section,
        )
        rendered[profile["name"]] = soul

    root_context = {
        **_defaults(),
        "hermes_agent_soul_base": SOUL_BASE,
        "hermes_agent_soul_text": "Root agent persona.",
        "hermes_agent_shared_a2a_section": section,
    }
    root_prompt = _jinja_env().from_string(composition).render(**root_context)
    rendered["root"] = root_prompt

    assert rendered
    for name, prompt in rendered.items():
        profile = next(
            (profile for profile in _profiles() if profile["name"] == name), None
        )
        if profile and profile.get("locked", False):
            assert section not in prompt, name
            continue
        prefix_bytes = prompt.encode()[: len(expected_prefix.encode())]
        assert prefix_bytes == expected_prefix.encode(), name
        assert prompt.startswith(expected_prefix + "\n\n"), name
        assert prompt[len(expected_prefix) + 2 :].strip(), name

    assert "hermes_agent_shared_a2a_section" in str(composition)


def test_shared_hierarchy_checksum_mismatch_fails_closed() -> None:
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "fetch_profile_souls.yml").read_text())
    task = next(
        task for task in tasks
        if task["name"] == "Verify the shared agent hierarchy checksum"
    )
    check = task["ansible.builtin.assert"]["that"][0]

    assert "hermes_agent_profile_soul_reads.results[-1].content | hash('sha256')" in check
    assert "hermes_agent_profile_soul_checksums[hermes_agent_shared_a2a_catalog_path]" in check
    assert "does not match its manifest sha256" in task["ansible.builtin.assert"]["fail_msg"]


def test_zammad_ops_soul_is_its_addendum_over_the_shared_base(tmp_path: Path) -> None:
    profile = next(p for p in _defaults()["hermes_agent_profiles"] if p["name"] == "zammad-ops")
    addendum = (ROLE_ROOT / "templates" / profile["soul_addendum_file"]).read_text()

    rendered = _render_profile_soul(profile, _fake_soul_bundle(tmp_path))

    assert profile["soul_addendum_file"] == "soul-zammad-ops.md.j2"
    assert rendered == f"{SOUL_BASE}\n\nShared bundle SOUL.\n\n{addendum.rstrip()}"
    assert "Never delete a ticket" in rendered


def test_bundle_profile_soul_is_bundle_base_plus_bundle_addendum(tmp_path: Path) -> None:
    profile = next(profile for profile in _profiles() if profile["name"] == "github-maint")
    bundle_path = _fake_soul_bundle(tmp_path)

    rendered = _render_profile_soul(profile, bundle_path)

    assert rendered == (
        f"{SOUL_BASE}\n\nShared bundle SOUL.\n\nGitHub maintenance bundle addendum."
    )


def test_orchestrator_soul_includes_local_addendum_and_bundle_lifecycle(tmp_path: Path) -> None:
    profile = next(profile for profile in _profiles() if profile["name"] == "orchestrator")
    bundle_path = _fake_soul_bundle(tmp_path)

    rendered = _render_profile_soul(profile, bundle_path)
    orchestrator_addendum = _jinja_env().from_string(
        (ROLE_ROOT / "templates" / profile["soul_addendum_file"]).read_text()
    ).render(
        hermes_agent_kanban_eligible_label=_defaults()[
            "hermes_agent_kanban_eligible_label"
        ]
    )

    assert rendered == (
        f"{SOUL_BASE}\n\nShared bundle SOUL.\n\n"
        f"{orchestrator_addendum}\n\n"
        "Kanban lifecycle bundle addendum."
    )
    assert "Only pull Vikunja tasks labelled `hermes-eligible`" in rendered
    assert "Kanban lifecycle bundle addendum." in rendered


def test_only_orchestrator_soul_contains_bundle_lifecycle(tmp_path: Path) -> None:
    bundle_path = _fake_soul_bundle(tmp_path)
    pack_souls = {
        profile["soul_standalone_file"]: "Verified pack soul."
        for profile in _profiles()
        if profile.get("soul_standalone_file", "").endswith(".soul.md")
    }
    rendered = {
        profile["name"]: _render_profile_soul(
            profile, bundle_path, hermes_agent_profile_soul_content=pack_souls
        )
        for profile in _profiles()
    }

    assert "Kanban lifecycle bundle addendum." in rendered["orchestrator"]
    assert all(
        "Kanban lifecycle bundle addendum." not in soul
        for name, soul in rendered.items()
        if name != "orchestrator"
    )


def test_mcp_tier_app_doc_is_appended_once_after_addendum(tmp_path: Path) -> None:
    profile = next(profile for profile in _profiles() if profile["name"] == "vikunja-pm")
    addendum = (ROLE_ROOT / "templates" / profile["soul_addendum_file"]).read_text().rstrip()
    bundle_path = _fake_soul_bundle(tmp_path)

    rendered = _render_profile_soul(profile, bundle_path)
    no_tier = _render_profile_soul({**profile, "mcp": []}, bundle_path)
    doubled = _render_profile_soul(
        {**profile, "mcp": ["vikunja_read", "vikunja_write"]}, bundle_path
    )

    assert rendered.startswith(f"{SOUL_BASE}\n\nShared bundle SOUL.\n\n{addendum}\n\n")
    assert "## Listing tasks" in rendered
    assert "Count, sort and filter only after all pages are fetched." in rendered
    assert "type: reference" not in rendered
    assert no_tier == f"{SOUL_BASE}\n\nShared bundle SOUL.\n\n{addendum}"
    assert doubled.count("## Listing tasks") == 1


def test_app_doc_without_frontmatter_is_appended_whole(tmp_path: Path) -> None:
    role_path = tmp_path / "hermes_agent"
    role_path.mkdir()
    llm_router = tmp_path / "llm_router"
    (llm_router / "defaults" / "main").mkdir(parents=True)
    (llm_router / "files" / "app-agents").mkdir(parents=True)
    shutil.copy(
        REPO_ROOT
        / "roles"
        / "llm_router"
        / "defaults"
        / "main"
        / "81-app-agents.yml",
        llm_router / "defaults" / "main" / "81-app-agents.yml",
    )
    (llm_router / "files" / "app-agents" / "vikunja.md").write_text(
        "## Plain doc\n\nNo frontmatter here.\n"
    )
    env = _jinja_env()
    env.filters["from_yaml"] = yaml.safe_load
    env.filters["regex_replace"] = _regex_replace
    env.globals["lookup"] = lambda plugin, source: (
        Path(source).read_text().rstrip() if plugin == "ansible.builtin.file"
        else sorted(glob.glob(source))
    )
    template = env.from_string((ROLE_ROOT / "templates" / "soul-app-docs.md.j2").read_text())

    rendered = template.render(item={"mcp": ["vikunja_write"]}, role_path=str(role_path))

    assert rendered == "\n\n## Plain doc\n\nNo frontmatter here."


def test_soul_writer_and_source_guard_render_the_same_text_for_every_profile(tmp_path: Path) -> None:
    pack_souls = {
        profile["soul_standalone_file"]: "Verified pack soul."
        for profile in _profiles()
        if profile.get("soul_standalone_file", "").endswith(".soul.md")
    }
    bundle_path = _fake_soul_bundle(tmp_path)

    for profile in _profiles():
        writer = _render_profile_soul(profile, bundle_path, hermes_agent_profile_soul_content=pack_souls)
        guard = _render_guard_soul(profile, bundle_path, hermes_agent_profile_soul_content=pack_souls)
        assert guard == writer, profile["name"]


def test_both_soul_writers_render_only_the_composition_template() -> None:
    for task_file in ("profiles.yml", "source_guard_check_file.yml"):
        text = (ROLE_ROOT / "tasks" / task_file).read_text()
        assert text.count("soul-composition.j2") == 1, task_file
        assert "soul-app-docs.md.j2" not in text, task_file


def _fake_soul_bundle(bundle_path: Path) -> Path:
    profiles_path = bundle_path / "soul" / "profiles"
    profiles_path.mkdir(parents=True)
    (bundle_path / "SOUL.md").write_text(f"{SOUL_BASE}\n\nShared bundle SOUL.")
    (profiles_path / "github-maint.md").write_text("GitHub maintenance bundle addendum.")
    (profiles_path / "homelab-admin.md").write_text("Homelab admin bundle addendum.")
    (profiles_path / "splunk-admin.md").write_text("Splunk admin bundle addendum.")
    (profiles_path / "kanban-lifecycle.md").write_text("Kanban lifecycle bundle addendum.")
    return bundle_path


def _regex_replace(value: str, pattern: str, replacement: str = "", ignorecase: bool = False,
                   multiline: bool = False) -> str:
    return re.sub(pattern, replacement, value)


def _soul_context(profile: dict[str, Any], bundle_path: Path, extra: dict[str, Any]) -> dict[str, Any]:
    return {
        **_defaults(),
        "item": profile,
        "role_path": str(ROLE_ROOT),
        "hermes_agent_bundle_path": str(bundle_path),
        "hermes_agent_soul_base": SOUL_BASE,
        "hermes_agent_kanban_eligible_label": _defaults()[
            "hermes_agent_kanban_eligible_label"
        ],
        **extra,
    }


def _soul_env(context: dict[str, Any]) -> Environment:
    env = _jinja_env()
    env.trim_blocks = True

    def lookup(plugin: str, source: str) -> Any:
        path = Path(source)
        if plugin == "ansible.builtin.file":
            return path.read_text().rstrip()
        if plugin == "ansible.builtin.template":
            return env.from_string(path.read_text()).render(**context)
        if plugin == "ansible.builtin.fileglob":
            return sorted(glob.glob(source))
        raise AssertionError(f"unexpected lookup plugin: {plugin}")

    env.globals["lookup"] = lookup
    env.filters["from_yaml"] = yaml.safe_load
    env.filters["regex_replace"] = _regex_replace
    return env


def _render_guard_soul(profile: dict[str, Any], bundle_path: Path, **extra: Any) -> str:
    context = _soul_context(profile, bundle_path, {
        "hermes_agent_source_guard_file": {"kind": "soul", "profile": profile},
        **extra,
    })
    env = _soul_env(context)
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "source_guard_check_file.yml").read_text())
    task = next(task for task in tasks if str(task.get("name", "")).startswith("Render the SOUL checksum"))
    context["hermes_agent_soul_text"] = env.from_string(task["vars"]["hermes_agent_soul_text"]).render(**context)
    return env.from_string(context["hermes_agent_soul_composition"]).render(**context)


def _render_profile_soul(profile: dict[str, Any], bundle_path: Path, **extra: Any) -> str:
    context = _soul_context(profile, bundle_path, extra)
    env = _soul_env(context)
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "profiles.yml").read_text())
    task = next(task for task in tasks if task["name"].startswith("Render the pinned SOUL.md"))
    for name, value in task.get("vars", {}).items():
        context[name] = env.from_string(value).render(**context)
    context["hermes_agent_soul_composition"] = env.from_string(
        context["hermes_agent_soul_composition"]
    ).render(**context)
    content = task["ansible.builtin.set_fact"]["_hermes_agent_soul_render"]
    return env.from_string(content).render(**context)
