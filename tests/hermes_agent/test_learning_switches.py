from __future__ import annotations

from typing import Any

from test_context_limits import _render, _sample_limits
from test_eval_profile_contract import _render_config as _render_profile_config
from test_profile_contract import _defaults, _jinja_env


def _config_with_memory_provider(provider: str) -> dict[str, Any]:
    defaults = _defaults()
    memory_nudge_interval = int(
        _jinja_env()
        .from_string(str(defaults["hermes_agent_memory_nudge_interval"]))
        .render(hermes_agent_memory_provider=provider)
    )
    _, config = _render(
        "config.yaml.j2",
        _sample_limits(),
        hermes_agent_memory_provider=provider,
        hermes_agent_memory_nudge_interval=memory_nudge_interval,
    )
    return config


def test_learning_switches_render_with_shared_defaults() -> None:
    defaults = _defaults()
    config = _config_with_memory_provider("hindsight")

    assert config["skills"] == {
        "creation_nudge_interval": 10,
        "write_approval": False,
    }
    assert config["memory"]["nudge_interval"] == 0
    assert config["curator"]["enabled"] is True
    assert "background_review" in defaults["hermes_agent_auxiliary_tasks"]
    assert config["auxiliary"]["background_review"].get("enabled", True) is True


def test_memory_nudge_interval_tracks_builtin_and_external_providers() -> None:
    assert _config_with_memory_provider("hindsight")["memory"]["nudge_interval"] == 0
    assert _config_with_memory_provider("builtin")["memory"]["nudge_interval"] == 10


def test_locked_profile_keeps_skills_disabled_with_learning_defaults() -> None:
    assert _defaults()["hermes_agent_skills_creation_nudge_interval"] == 10
    profile = next(
        profile
        for profile in _defaults()["hermes_agent_profiles"]
        if profile["name"] == "semaphore-converge"
    )
    config = _render_profile_config(profile, "hindsight")

    assert profile["locked"] is True
    assert "skills" in config["agent"]["disabled_toolsets"]
    assert all(
        "skills" not in toolsets
        for toolsets in config.get("platform_toolsets", {}).values()
    )


def test_every_non_locked_profile_renders_shared_learning_and_skill_settings() -> None:
    defaults = _defaults()
    for profile in defaults["hermes_agent_profiles"]:
        if profile.get("locked", False):
            continue

        config = _render_profile_config(profile, "hindsight")

        assert config["skills"] == {
            "creation_nudge_interval": defaults[
                "hermes_agent_skills_creation_nudge_interval"
            ],
            "write_approval": defaults["hermes_agent_skills_write_approval"],
        }, profile["name"]
        assert config["memory"]["nudge_interval"] == 0, profile["name"]
        assert config["curator"]["enabled"] is defaults["hermes_agent_curator_enabled"], profile["name"]
        assert config["auxiliary"]["background_review"].get("enabled", True) is True, profile["name"]


def test_main_agent_keeps_skill_manage_available() -> None:
    defaults = _defaults()
    config = _config_with_memory_provider("hindsight")
    slack_toolsets = _jinja_env().from_string(
        str(defaults["hermes_agent_slack_toolsets"])
    ).render(
        hermes_agent_api_server_toolsets=defaults["hermes_agent_api_server_toolsets"],
        hermes_agent_a2a_peers=[],
    )

    assert defaults["hermes_agent_skills_creation_nudge_interval"] == 10
    assert "skills" not in config["agent"]["disabled_toolsets"]
    assert "skills" in defaults["hermes_agent_api_server_toolsets"]
    assert "skills" in defaults["hermes_agent_cron_toolsets"]
    assert "'skills'" in slack_toolsets
