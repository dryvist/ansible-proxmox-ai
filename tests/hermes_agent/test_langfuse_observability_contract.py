"""Hermes Langfuse tracing is enabled only with both credentials."""

from __future__ import annotations

from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

from _role_files import role_defaults

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "hermes_agent"
TEMPLATES = ROLE_ROOT / "templates"


def _jinja_env() -> Environment:
    env = Environment(autoescape=False, loader=FileSystemLoader(TEMPLATES))
    env.filters["bool"] = bool
    return env


def _enabled(public_key: str, secret_key: str, *, isolated: bool = False) -> bool:
    expression = role_defaults(ROLE_ROOT)["hermes_agent_langfuse_enabled"]
    rendered = _jinja_env().from_string(str(expression)).render(
        hermes_agent_langfuse_public_key=public_key,
        hermes_agent_langfuse_secret_key=secret_key,
        hermes_agent_is_isolated=isolated,
    )
    return rendered.strip().lower() in {"true", "yes", "1"}


def _expected_plugins(langfuse_enabled: bool) -> list[str]:
    defaults = role_defaults(ROLE_ROOT)
    names = [plugin["name"] for plugin in defaults["hermes_agent_plugins_core"]]
    if langfuse_enabled:
        names += [plugin["name"] for plugin in defaults["hermes_agent_plugins_langfuse"]]
    return names


def _env_values(rendered: str) -> dict[str, str]:
    return dict(
        line.split("=", 1)
        for line in rendered.splitlines()
        if "=" in line and not line.startswith("#")
    )


def test_langfuse_requires_both_keys_and_renders_sanitized_config() -> None:
    collector_endpoint = "https://otel.collector.example.test"
    langfuse_host = "https://langfuse.example.test"
    base_url_template = str(
        role_defaults(ROLE_ROOT)["hermes_agent_langfuse_base_url"]
    )
    collector_base_url = _jinja_env().from_string(base_url_template).render(
        ai_orchestration_otel_endpoint=collector_endpoint,
    )
    assert collector_base_url == collector_endpoint

    cases = (
        ("", "", False),
        ("pk-lf-test", "", False),
        ("", "sk-lf-test", False),
        ("pk-lf-test", "sk-lf-test", True),
    )
    config = _jinja_env().get_template("config-plugins.yaml.j2")
    env_template = _jinja_env().get_template("hermes-env-langfuse.j2")

    for public_key, secret_key, expected in cases:
        enabled = _enabled(public_key, secret_key)
        assert enabled is expected
        context = {
            "hermes_agent_langfuse_enabled": enabled,
            "hermes_agent_plugins_enabled": _expected_plugins(enabled),
            "hermes_agent_langfuse_public_key": public_key,
            "hermes_agent_langfuse_secret_key": secret_key,
            "hermes_agent_langfuse_base_url": collector_base_url,
        }

        plugin_config = yaml.safe_load(config.render(**context)) or {}
        plugins = plugin_config.get("plugins", {}).get("enabled", [])
        assert ("langfuse" in plugins) is expected
        assert plugins == _expected_plugins(enabled)

        values = _env_values(env_template.render(**context))
        langfuse_values = {
            key: value for key, value in values.items() if key.startswith("HERMES_LANGFUSE_")
        }
        assert bool(langfuse_values) is expected
        if expected:
            assert langfuse_values == {
                "HERMES_LANGFUSE_PUBLIC_KEY": public_key,
                "HERMES_LANGFUSE_SECRET_KEY": secret_key,
                "HERMES_LANGFUSE_BASE_URL": collector_endpoint,
                "HERMES_LANGFUSE_CAPTURE": "sanitized",
                "HERMES_LANGFUSE_ENV": "production",
            }
            # Langfuse SDK appends this override to base_url:
            # https://github.com/langfuse/langfuse-python/blob/v4.18.0/langfuse/_client/span_processor.py
            assert values["LANGFUSE_OTEL_TRACES_EXPORT_PATH"] == "v1/traces"
            assert langfuse_values["HERMES_LANGFUSE_BASE_URL"] != langfuse_host
        else:
            assert "LANGFUSE_OTEL_TRACES_EXPORT_PATH" not in values


def test_langfuse_enablement_depends_only_on_keys_for_any_identity() -> None:
    for isolated in (False, True):
        assert _enabled("pk-lf-test", "sk-lf-test", isolated=isolated)
        assert not _enabled("", "sk-lf-test", isolated=isolated)
        assert not _enabled("pk-lf-test", "", isolated=isolated)


def test_root_and_profile_templates_share_the_gated_partials() -> None:
    includes = {
        "config.yaml.j2": "config-plugins.yaml.j2",
        "config-profile.yaml.j2": "config-plugins.yaml.j2",
        "hermes-env.j2": "hermes-env-langfuse.j2",
        "hermes-env-profile.j2": "hermes-env-langfuse.j2",
    }
    for template, partial in includes.items():
        source = (TEMPLATES / template).read_text()
        assert f"{{% include '{partial}' %}}" in source


def test_credentials_are_read_from_the_agent_openbao_view() -> None:
    source = (REPO_ROOT / "inventory/group_vars/hermes_agent_group/00-agent-settings.yml").read_text()
    assert "hermes_agent_bao.LANGFUSE_PUBLIC_KEY" in source
    assert "hermes_agent_bao.LANGFUSE_SECRET_KEY" in source
    assert "lookup('env', 'LANGFUSE_" not in source


def test_managed_sdk_pin_matches_the_supported_plugin_imports() -> None:
    defaults = role_defaults(ROLE_ROOT)
    assert defaults["hermes_agent_langfuse_sdk_version"] == "4.18.0"
    plugins = (ROLE_ROOT / "defaults/main/155-plugins.yml").read_text()
    assert "langfuse{{ hermes_agent_langfuse_sdk_pin }}" in plugins
    assert "from langfuse import Langfuse, propagate_attributes" in (
        ROLE_ROOT / "tasks/assert_plugins.yml"
    ).read_text()


def test_retired_otel_plugin_and_environment_are_absent() -> None:
    checked_roots = (
        ROLE_ROOT / "defaults",
        ROLE_ROOT / "tasks",
        TEMPLATES,
        REPO_ROOT / "inventory/group_vars/hermes_agent_group",
        REPO_ROOT / "tests/hermes_agent",
    )
    sources = "\n".join(
        path.read_text()
        for root in checked_roots
        for path in root.rglob("*")
        if path.is_file() and path.suffix in {".j2", ".yml", ".yaml", ".py"}
    )
    retired_plugin = "observability/" + "otel"
    retired_env_prefix = "HERMES_" + "OTEL_"
    assert retired_plugin not in sources
    assert retired_env_prefix not in sources
