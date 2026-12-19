from __future__ import annotations

import ast

import pytest
import yaml

import test_eval_profile_api_server_key as profile_env_render
from test_eval_profile_api_server_key import _env_values, _render_profile_env
from test_eval_profile_contract import _render_config
from test_profile_contract import REPO_ROOT, ROLE_ROOT, _RENDER_CONTEXT, _defaults, _jinja_env, _profiles


PLUGIN_NAMES = ["youtrack-tools", "youtrack-bulk"]
INSTALLED_PLUGIN_NAMES = [*PLUGIN_NAMES, "clerk-envelope-guard"]


def _plugin_homes(profile_select: list[str], enabled: bool) -> list[str]:
    expression = _defaults()["hermes_agent_youtrack_clerk_plugin_homes"]
    rendered = _jinja_env().from_string(str(expression)).render(
        hermes_agent_hermes_home="/var/lib/hermes",
        hermes_agent_profiles=_profiles(),
        hermes_agent_profile_select=profile_select,
        hermes_youtrack_clerk_plugins_enabled=enabled,
    )
    return ast.literal_eval(rendered.strip())


def _guard_plugin_homes(profile_select: list[str]) -> list[str]:
    expression = _defaults()["hermes_agent_youtrack_clerk_guard_plugin_homes"]
    rendered = _jinja_env().from_string(str(expression)).render(
        hermes_agent_hermes_home="/var/lib/hermes",
        hermes_agent_profiles=_profiles(),
        hermes_agent_profile_select=profile_select,
    )
    return ast.literal_eval(rendered.strip())


def _open_names(key: str, homes: list[str], enabled: bool, guard_homes: list[str]) -> list[str]:
    expression = _defaults()[key]
    rendered = _jinja_env().from_string(str(expression)).render(
        hermes_agent_homeassistant_enabled=False,
        hermes_agent_youtrack_clerk_plugin_homes=homes,
        hermes_agent_youtrack_clerk_guard_plugin_homes=guard_homes,
        hermes_youtrack_clerk_plugins_enabled=enabled,
    )
    return ast.literal_eval(rendered.strip())


def _secret_field(descriptor: dict) -> str:
    return _jinja_env().filters["dryvist.homelab.secret_path"](descriptor, form="field")


def _roster_domains() -> dict:
    return yaml.safe_load(
        (REPO_ROOT / "inventory/group_vars/all/openbao_secrets/11-roster-domains.yml").read_text()
    )


def _youtrack_url_path() -> dict:
    return _roster_domains()["openbao_secrets_youtrack_url_path"]


def _hermes_extra_paths(enabled: bool) -> list[dict]:
    rendered = _jinja_env().from_string(
        str(_roster_domains()["openbao_secrets_agent_extra_paths"]["hermes"])
    ).render(
        hermes_youtrack_clerk_plugins_enabled=enabled,
        openbao_secrets_youtrack_url_path=_youtrack_url_path(),
    )
    return ast.literal_eval(rendered.strip())


def _render_clerk_env(enabled: bool, bao: dict[str, str], profile: dict | None = None) -> dict[str, str]:
    selected_profile = profile or next(p for p in _profiles() if p["name"] == "youtrack-clerk")
    rendered = _render_profile_env(
        selected_profile,
        "eval-api-server-fixture",
        hermes_youtrack_clerk_plugins_enabled=enabled,
        hermes_agent_bao=bao,
        hermes_agent_slack_allowed_users="U-OPERATOR,U-OTHER",
        openbao_secrets_youtrack_url_path=_youtrack_url_path(),
    )
    return _env_values(rendered)


def test_first_party_plugins_install_only_into_selected_youtrack_clerk_home() -> None:
    defaults = _defaults()
    homes_off = _plugin_homes([], enabled=False)
    homes = _plugin_homes([], enabled=True)
    selected_elsewhere = _plugin_homes(["github-maint"], enabled=True)
    guard_homes = _guard_plugin_homes([])
    guard_selected_elsewhere = _guard_plugin_homes(["github-maint"])

    assert homes_off == []
    assert homes == ["/var/lib/hermes/profiles/youtrack-clerk"]
    assert selected_elsewhere == []
    assert guard_homes == ["/var/lib/hermes/profiles/youtrack-clerk"]
    assert guard_selected_elsewhere == []
    tool_plugins = defaults["hermes_agent_plugins_youtrack_clerk"]
    assert [plugin["name"] for plugin in tool_plugins] == PLUGIN_NAMES
    assert [plugin["src"].rsplit("/", 1)[-1] for plugin in tool_plugins] == PLUGIN_NAMES
    assert all(plugin["requirements"] == [] for plugin in defaults["hermes_agent_plugins_youtrack_clerk"])
    assert defaults["hermes_agent_plugins_youtrack_clerk_guard"] == [
        {
            "name": "clerk-envelope-guard",
            "src": "{{ hermes_agent_bundle_guest_dir }}/plugins/clerk-envelope-guard",
            "requirements": [],
        }
    ]
    shared_names = {plugin["name"] for plugin in defaults["hermes_agent_plugins_core"]}
    shared_names.update(plugin["name"] for plugin in defaults["hermes_agent_plugins_langfuse"])
    assert not set(INSTALLED_PLUGIN_NAMES) & shared_names

    install_tasks = yaml.safe_load((ROLE_ROOT / "tasks/install_plugins.yml").read_text())
    task = next(task for task in install_tasks if "YouTrack plugins" in task["name"])
    assert task["vars"]["hermes_runtime_plugins"] == "{{ hermes_agent_plugins_youtrack_clerk }}"
    assert task["vars"]["hermes_runtime_plugin_homes"] == "{{ hermes_agent_youtrack_clerk_plugin_homes }}"
    assert task["when"] == "hermes_agent_youtrack_clerk_plugin_homes | length > 0"
    guard_task = next(task for task in install_tasks if "clerk-envelope-guard" in task["name"])
    assert guard_task["ansible.builtin.import_role"] == task["ansible.builtin.import_role"]
    assert guard_task["vars"]["hermes_runtime_plugins"] == "{{ hermes_agent_plugins_youtrack_clerk_guard }}"
    assert guard_task["vars"]["hermes_runtime_plugin_homes"] == "{{ hermes_agent_youtrack_clerk_guard_plugin_homes }}"
    assert guard_task["when"] == "hermes_agent_youtrack_clerk_guard_plugin_homes | length > 0"


def test_only_youtrack_clerk_config_enables_and_lifts_the_two_plugin_toolsets() -> None:
    homes_off = _plugin_homes([], enabled=False)
    guard_homes = _guard_plugin_homes([])
    plugins_off = _open_names("hermes_agent_profile_plugins_open", homes_off, enabled=False, guard_homes=guard_homes)
    toolsets_off = _open_names("hermes_agent_profile_toolsets_open", homes_off, enabled=False, guard_homes=guard_homes)
    homes = _plugin_homes([], enabled=True)
    plugin_open = _open_names("hermes_agent_profile_plugins_open", homes, enabled=True, guard_homes=guard_homes)
    toolset_open = _open_names("hermes_agent_profile_toolsets_open", homes, enabled=True, guard_homes=guard_homes)
    youtrack = next(profile for profile in _profiles() if profile["name"] == "youtrack-clerk")
    vikunja = next(profile for profile in _profiles() if profile["name"] == "vikunja-clerk")

    assert plugins_off == ["clerk-envelope-guard"]
    assert toolsets_off == []
    config_off = _render_config(
        youtrack,
        "hindsight",
        hermes_youtrack_clerk_plugins_enabled=False,
        hermes_agent_profile_plugins_open=plugins_off,
        hermes_agent_profile_toolsets_open=toolsets_off,
    )
    assert config_off["plugins"] == {"enabled": ["clerk-envelope-guard"]}
    assert config_off["platform_toolsets"] == {"api_server": ["todo"], "cli": ["todo"]}

    config = _render_config(
        youtrack,
        "hindsight",
        hermes_youtrack_clerk_plugins_enabled=True,
        hermes_agent_profile_plugins_open=plugin_open,
        hermes_agent_profile_toolsets_open=toolset_open,
    )
    assert config["plugins"] == {"enabled": INSTALLED_PLUGIN_NAMES}
    assert config["platform_toolsets"] == {
        "api_server": ["todo", *PLUGIN_NAMES],
        "cli": ["todo", *PLUGIN_NAMES],
    }
    assert not set(PLUGIN_NAMES) & set(config["agent"]["disabled_toolsets"])

    other_config = _render_config(
        vikunja,
        "hindsight",
        hermes_youtrack_clerk_plugins_enabled=True,
        hermes_agent_profile_plugins_open=plugin_open,
        hermes_agent_profile_toolsets_open=toolset_open,
    )
    assert "plugins" not in other_config
    assert other_config["platform_toolsets"] == {"api_server": ["todo"], "cli": ["todo"]}


def test_tracker_bank_toolsets_do_not_bypass_disabled_clerk_plugins() -> None:
    youtrack = next(profile for profile in _profiles() if profile["name"] == "youtrack-clerk")
    assert youtrack["locked"] is True
    assert youtrack["memory_bank_id"]

    config = _render_config(
        youtrack,
        "hindsight",
        hermes_youtrack_clerk_plugins_enabled=False,
        hermes_agent_tracker_bank_tools_enabled=True,
        hermes_agent_hindsight_config_api_url="https://hindsight.example.test",
        hermes_agent_tracker_bank_tool_names=[],
    )

    assert all(not (set(PLUGIN_NAMES) & set(toolsets)) for toolsets in config["platform_toolsets"].values())


def test_gateway_hides_clerk_plugin_toolsets_when_the_switch_is_off() -> None:
    profile = next(profile for profile in _profiles() if profile["name"] == "youtrack-clerk")
    advertised = _jinja_env().from_string(profile["a2a"]["advertised_toolsets"]).render(
        hermes_youtrack_clerk_plugins_enabled=False,
    )
    profile["a2a"]["advertised_toolsets"] = yaml.safe_load(advertised)
    context = {
        **_defaults(),
        **_RENDER_CONTEXT,
        "hermes_agent_profiles": [profile],
        "hermes_agent_api_server_key": "",
        "hermes_agent_a2a_inbound_enabled": True,
        "hermes_agent_a2a_inbound_port": 8000,
    }

    rendered = _jinja_env().get_template("config-gateway.yaml.j2").render(**context)
    config = yaml.safe_load(rendered)

    assert config["gateway"]["platforms"]["a2a"]["extra"]["agents"]["youtrack-clerk"]["advertised_toolsets"] == [
        "youtrack_write"
    ]


def test_clerk_secret_paths_are_fetched_only_when_the_switch_is_on() -> None:
    base = [
        {"config": True, "service": "slack", "instance": "hermes"},
    ]
    gated = [
        {"zone": "int", "service": "youtrack", "instance": "youtrack-clerk", "access": "rw"},
        {"zone": "ext-slack", "service": "youtrack-clerk", "instance": "main", "access": "rw"},
        {"config": True, "service": "slack", "instance": "youtrack-clerk"},
        _youtrack_url_path(),
    ]

    assert _hermes_extra_paths(False) == base
    assert _hermes_extra_paths(True) == base + gated


def test_youtrack_clerk_secret_path_descriptors_do_not_use_prefix() -> None:
    source = (ROLE_ROOT / "templates" / "hermes-env-profile.j2").read_text()
    youtrack_clerk_block = source.split("# Only youtrack-clerk gets a bot token", 1)[1].split("{% else %}", 1)[0]

    assert "'prefix'" not in youtrack_clerk_block


def test_clerk_env_reads_only_its_seeded_leaves_and_stays_blank_elsewhere() -> None:
    url_descriptor = {
        **_youtrack_url_path(),
        "setting": "URL",
    }
    token_descriptor = {
        "zone": "int",
        "service": "youtrack",
        "instance": "youtrack-clerk",
        "access": "rw",
        "kind": "API_TOKEN",
    }
    bot_token_descriptor = {
        "zone": "ext-slack",
        "service": "youtrack-clerk",
        "instance": "main",
        "access": "rw",
        "kind": "BOT_TOKEN",
    }
    leaf_values = {
        _secret_field(url_descriptor): "https://youtrack.example.test",
        _secret_field(token_descriptor): "leaf-api-token",
        _secret_field(bot_token_descriptor): "leaf-bot-token",
        "SLACK_YOUTRACK_CLERK_HOME_CHANNEL": "C_APPROVALS",
        "SLACK_BOT_TOKEN": "generic-slack-bot-token",
    }
    clerk_off = _render_clerk_env(False, leaf_values)

    assert clerk_off["YOUTRACK_TOKEN"] == ""
    assert clerk_off["SLACK_BOT_TOKEN"] == ""
    assert clerk_off["YOUTRACK_URL"] == ""
    assert clerk_off["YOUTRACK_APPROVALS_CHANNEL"] == ""
    assert clerk_off["YOUTRACK_APPROVER_USER"] == ""

    clerk_on = _render_clerk_env(True, leaf_values)
    assert clerk_on["YOUTRACK_URL"] == "https://youtrack.example.test"
    assert clerk_on["YOUTRACK_TOKEN"] == "leaf-api-token"
    assert clerk_on["SLACK_BOT_TOKEN"] == "leaf-bot-token"
    assert clerk_on["YOUTRACK_APPROVALS_CHANNEL"] == "C_APPROVALS"
    assert clerk_on["YOUTRACK_APPROVER_USER"] == "U-OPERATOR"
    assert clerk_on["SLACK_APP_TOKEN"] == ""

    orchestrator = next(p for p in _profiles() if p["name"] == "orchestrator")
    orchestrator_on = _render_clerk_env(True, leaf_values, profile=orchestrator)
    assert all(
        orchestrator_on[name] == ""
        for name in (
            "YOUTRACK_URL",
            "YOUTRACK_TOKEN",
            "SLACK_BOT_TOKEN",
            "YOUTRACK_APPROVALS_CHANNEL",
            "YOUTRACK_APPROVER_USER",
        )
    )


def test_clerk_youtrack_mcp_uses_its_own_leaf_over_the_shared_host_token() -> None:
    clerk = next(profile for profile in _profiles() if profile["name"] == "youtrack-clerk")
    token_descriptor = {
        "zone": "int",
        "service": "youtrack",
        "instance": "youtrack-clerk",
        "access": "rw",
        "kind": "API_TOKEN",
    }
    clerk_token = "clerk-mcp-token-fixture"
    shared_host_token = "shared-host-token-fixture"

    rendered = _render_profile_env(
        clerk,
        "eval-api-server-fixture",
        hermes_agent_bao={_secret_field(token_descriptor): clerk_token},
        hermes_agent_is_isolated=True,
        hermes_agent_youtrack_mcp_enabled=True,
        hermes_agent_youtrack_mcp_token=shared_host_token,
    )
    values = _env_values(rendered)

    assert values["YOUTRACK_MCP_TOKEN"] == clerk_token
    assert values["YOUTRACK_MCP_TOKEN"] != shared_host_token


def test_clerk_youtrack_mcp_requires_its_own_leaf(monkeypatch) -> None:
    clerk = next(profile for profile in _profiles() if profile["name"] == "youtrack-clerk")
    environment = _jinja_env()

    def mandatory(value, message=""):
        if not value:
            raise ValueError(message)
        return value

    environment.filters["mandatory"] = mandatory
    monkeypatch.setattr(profile_env_render, "_jinja_env", lambda: environment)

    with pytest.raises(ValueError, match="YOUTRACK_MCP_TOKEN missing from the youtrack-clerk OpenBao leaf"):
        _render_profile_env(
            clerk,
            "eval-api-server-fixture",
            hermes_agent_bao={},
            hermes_agent_is_isolated=True,
            hermes_agent_youtrack_mcp_enabled=True,
            hermes_agent_youtrack_mcp_token="shared-host-token-fixture",
        )


def test_other_profile_envs_do_not_add_a_youtrack_mcp_override() -> None:
    shared_host_token = "shared-host-token-fixture"

    for profile in _profiles():
        if profile["name"] == "youtrack-clerk":
            continue

        rendered = _render_profile_env(
            profile,
            "eval-api-server-fixture",
            hermes_agent_bao={},
            hermes_agent_is_isolated=True,
            hermes_agent_youtrack_mcp_enabled=True,
            hermes_agent_youtrack_mcp_token=shared_host_token,
        )

        assert "YOUTRACK_MCP_TOKEN" not in _env_values(rendered), profile["name"]
