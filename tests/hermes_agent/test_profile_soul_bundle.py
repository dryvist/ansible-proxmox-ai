from __future__ import annotations

import glob
import hashlib
import re
import shutil
from pathlib import Path
from typing import Any

import yaml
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

    rendered = _render_profile_soul(
        profile,
        _fake_soul_bundle(tmp_path),
        hermes_agent_profile_soul_content={"vikunja-clerk.soul.md": "Verified pack soul."},
    )

    assert rendered == f"{SOUL_BASE}\n\nVerified pack soul."


def test_zammad_ops_soul_is_its_addendum_over_the_shared_base(tmp_path: Path) -> None:
    profile = next(profile for profile in _profiles() if profile["name"] == "zammad-ops")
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


PRE_COMPOSITION_SHA256 = {
    "eval": "1e288e5513f3842c4692771d4a3e87cb98983aab23316bc7b11a05332d697b24",
    "github-maint": "a2ecc4fc5a26049eeadf914dcecf2de8cc9a10e5349c7c18644ccbb6dba20246",
    "homelab-admin": "6a597cb9ee78fa37d320b06440f9ac5da58fa265f7a928ce65419e6b78691820",
    "orchestrator": "de1b06d1658993460bb5b70a531b5a84fa9f472ee26056672463c71fe86cf79c",
    "splunk-admin": "9aacaf07d40b0d2d2facd00adf1187a74c10441324b8228bc85377c627825ae4",
    "tracker-reporter": "6b33c2cf48399ed15e0ec1af8f41ac456db6a9cb683e44bd2bde86f5d68c8550",
    "vikunja-clerk": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-clerk-acceptance": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-clerk-hermes": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-clerk-inbox": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-clerk-jobs": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-clerk-openhands": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-clerk-pepper": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-clerk-untrusted": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-clerk-workstation": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-nightly": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-nightly-acceptance": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-pm": "ba5959619d547e838748d10ff7923411e38c4b8553614327bf58cee33b00d738",
    "vikunja-triage": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-triage-acceptance": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-windows": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "vikunja-windows-acceptance": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "youtrack-clerk": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "zammad-clerk": "4c5c0ec4a68985477461fb9f8460287f4cf6075b01d60dc42c77812343fe6309",
    "zammad-ops": "7811f3602180cf05719a32ef50aa9ee37f706bb442abfcf9013cdc36f8993a2d",
}


def test_every_profile_soul_is_the_pinned_composition(tmp_path: Path) -> None:
    # Both the SOUL writer and the source guard render soul-composition.j2 and nothing else.
    for task_file in ("profiles.yml", "source_guard_check_file.yml"):
        text = (ROLE_ROOT / "tasks" / task_file).read_text()
        assert text.count("soul-composition.j2") == 1, task_file
        assert "soul-app-docs.md.j2" not in text, task_file

    # Pinned before the composition moved into the template: the output bytes are unchanged.
    # The hashes include the MCP tiers' app-agent docs, so re-pin them when those docs change.
    pack_souls = {
        profile["soul_standalone_file"]: "Verified pack soul."
        for profile in _profiles()
        if profile.get("soul_standalone_file", "").endswith(".soul.md")
    }
    bundle_path = _fake_soul_bundle(tmp_path)
    rendered = {
        profile["name"]: _render_profile_soul(
            profile, bundle_path, hermes_agent_profile_soul_content=pack_souls
        )
        for profile in _profiles()
    }

    assert {
        name: hashlib.sha256(text.encode()).hexdigest() for name, text in rendered.items()
    } == PRE_COMPOSITION_SHA256


def test_app_doc_without_frontmatter_is_appended_whole(tmp_path: Path) -> None:
    role_path = tmp_path / "hermes_agent"
    role_path.mkdir()
    llm_router = tmp_path / "llm_router"
    (llm_router / "defaults" / "main").mkdir(parents=True)
    (llm_router / "files" / "app-agents").mkdir(parents=True)
    shutil.copy(
        ROLE_ROOT.parent / "llm_router" / "defaults" / "main" / "81-app-agents.yml",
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


def _render_profile_soul(profile: dict[str, Any], bundle_path: Path, **extra: Any) -> str:
    env = _jinja_env()
    env.trim_blocks = True
    context: dict[str, Any] = {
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

    def lookup(plugin: str, source: str) -> str:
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
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "profiles.yml").read_text())
    task = next(task for task in tasks if task["name"].startswith("Render the pinned SOUL.md"))
    for name, value in task.get("vars", {}).items():
        context[name] = env.from_string(value).render(**context)
    context["hermes_agent_soul_composition"] = env.from_string(
        context["hermes_agent_soul_composition"]
    ).render(**context)
    content = task["ansible.builtin.set_fact"]["_hermes_agent_soul_render"]
    return env.from_string(content).render(**context)
