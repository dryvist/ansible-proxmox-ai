from __future__ import annotations

import ast

import yaml

from test_eval_profile_contract import _render_config
from test_profile_contract import ROLE_ROOT, _defaults, _jinja_env, _profiles


PLUGIN_NAMES = ["youtrack-tools", "youtrack-bulk"]


def _plugin_homes(profile_select: list[str]) -> list[str]:
    expression = _defaults()["hermes_agent_youtrack_clerk_plugin_homes"]
    rendered = _jinja_env().from_string(str(expression)).render(
        hermes_agent_hermes_home="/var/lib/hermes",
        hermes_agent_profiles=_profiles(),
        hermes_agent_profile_select=profile_select,
    )
    return ast.literal_eval(rendered.strip())


def _open_names(key: str, homes: list[str]) -> list[str]:
    expression = _defaults()[key]
    rendered = _jinja_env().from_string(str(expression)).render(
        hermes_agent_homeassistant_enabled=False,
        hermes_agent_youtrack_clerk_plugin_homes=homes,
    )
    return ast.literal_eval(rendered.strip())


def test_first_party_plugins_install_only_into_selected_youtrack_clerk_home() -> None:
    defaults = _defaults()
    homes = _plugin_homes([])
    selected_elsewhere = _plugin_homes(["github-maint"])

    assert homes == ["/var/lib/hermes/profiles/youtrack-clerk"]
    assert selected_elsewhere == []
    assert [plugin["name"] for plugin in defaults["hermes_agent_plugins_youtrack_clerk"]] == PLUGIN_NAMES
    assert [plugin["src"].rsplit("/", 1)[-1] for plugin in defaults["hermes_agent_plugins_youtrack_clerk"]] == PLUGIN_NAMES
    assert all(plugin["requirements"] == [] for plugin in defaults["hermes_agent_plugins_youtrack_clerk"])
    shared_names = {plugin["name"] for plugin in defaults["hermes_agent_plugins_core"]}
    shared_names.update(plugin["name"] for plugin in defaults["hermes_agent_plugins_langfuse"])
    assert not set(PLUGIN_NAMES) & shared_names

    install_tasks = yaml.safe_load((ROLE_ROOT / "tasks/install_plugins.yml").read_text())
    task = next(task for task in install_tasks if "YouTrack plugins" in task["name"])
    assert task["vars"]["hermes_runtime_plugins"] == "{{ hermes_agent_plugins_youtrack_clerk }}"
    assert task["vars"]["hermes_runtime_plugin_homes"] == "{{ hermes_agent_youtrack_clerk_plugin_homes }}"
    assert task["when"] == "hermes_agent_youtrack_clerk_plugin_homes | length > 0"


def test_only_youtrack_clerk_config_enables_and_lifts_the_two_plugin_toolsets() -> None:
    homes = _plugin_homes([])
    plugin_open = _open_names("hermes_agent_profile_plugins_open", homes)
    toolset_open = _open_names("hermes_agent_profile_toolsets_open", homes)
    youtrack = next(profile for profile in _profiles() if profile["name"] == "youtrack-clerk")
    vikunja = next(profile for profile in _profiles() if profile["name"] == "vikunja-clerk")

    config = _render_config(
        youtrack,
        "hindsight",
        hermes_agent_profile_plugins_open=plugin_open,
        hermes_agent_profile_toolsets_open=toolset_open,
    )
    assert config["plugins"] == {"enabled": PLUGIN_NAMES}
    assert config["platform_toolsets"] == {
        "api_server": ["todo", *PLUGIN_NAMES],
        "cli": ["todo", *PLUGIN_NAMES],
    }
    assert not set(PLUGIN_NAMES) & set(config["agent"]["disabled_toolsets"])

    other_config = _render_config(
        vikunja,
        "hindsight",
        hermes_agent_profile_plugins_open=plugin_open,
        hermes_agent_profile_toolsets_open=toolset_open,
    )
    assert "plugins" not in other_config
    assert other_config["platform_toolsets"] == {"api_server": ["todo"], "cli": ["todo"]}
