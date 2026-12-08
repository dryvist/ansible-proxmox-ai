"""Keep guest HTTP helpers and verification gates on the isolated proxy path."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles/hermes_agent"
PROXY_URL = "http://proxy.example.test:3128"
PROXY_ENVIRONMENT = {
    "http_proxy": PROXY_URL,
    "https_proxy": PROXY_URL,
    "no_proxy": "localhost,127.0.0.1,::1",
    "HTTP_PROXY": PROXY_URL,
    "HTTPS_PROXY": PROXY_URL,
    "NO_PROXY": "localhost,127.0.0.1,::1",
}
HTTP_UNITS = (
    "hermes-browser-use-chromium.service.j2",
    "hermes-brain-watchdog.service.j2",
    "hermes-brain-sync.service.j2",
    "hermes-brain-watchdog-alert.service.j2",
    "hermes-unit-alert@.service.j2",
    "hermes-gh-token.service.j2",
    "hermes-vikunja-bridge.service.j2",
)


def _render_unit(template_name: str, proxy_environment: dict[str, str]) -> str:
    env = Environment(
        autoescape=False,
        loader=FileSystemLoader(ROLE_ROOT / "templates"),
        undefined=StrictUndefined,
    )
    env.filters["to_json"] = json.dumps
    env.filters["comment"] = lambda value: "\n".join(
        f"# {line}" for line in str(value).splitlines()
    )
    return env.get_template(template_name).render(
        ansible_managed="managed by test",
        hermes_agent_user="hermes",
        hermes_agent_home="/home/hermes",
        hermes_agent_hermes_home="/home/hermes/.hermes",
        hermes_agent_chromium_executable="/usr/bin/chromium",
        hermes_agent_browser_args=["--no-sandbox"],
        hermes_agent_browser_use_cdp_port=9222,
        hermes_agent_browser_use_home="/home/hermes/.browser-use",
        hermes_agent_brain_watchdog_script_path="/usr/local/bin/hermes-brain-watchdog.sh",
        hermes_agent_brain_watchdog_interval="2min",
        hermes_agent_brain_sync_env_path="/etc/hermes-brain-sync.env",
        hermes_agent_brain_sync_script_path="/usr/local/bin/hermes-brain-sync.sh",
        hermes_agent_github_identity_env_path="/etc/hermes-gh-token.env",
        hermes_agent_github_identity_helper_path="/usr/local/bin/hermes-gh-token.py",
        hermes_agent_vikunja_bridge_env_file="/etc/hermes-vikunja-bridge.env",
        hermes_agent_vikunja_bridge_script_name="vikunja-bridge.py",
        hermes_agent_unit_restart_interval_sec="1h",
        hermes_agent_unit_restart_burst=5,
        hermes_agent_proxy_environment=proxy_environment,
    )


@pytest.mark.parametrize("template_name", HTTP_UNITS)
def test_isolated_guest_http_units_use_proxy_environment(template_name: str) -> None:
    unit = _render_unit(template_name, PROXY_ENVIRONMENT)

    for key, value in PROXY_ENVIRONMENT.items():
        assert f"Environment={json.dumps(f'{key}={value}')}" in unit.splitlines()


@pytest.mark.parametrize("template_name", HTTP_UNITS)
def test_non_isolated_guest_http_units_have_no_proxy_environment(template_name: str) -> None:
    unit = _render_unit(template_name, {})

    assert not any(f'Environment="{key}=' in unit for key in PROXY_ENVIRONMENT)


@pytest.mark.parametrize(
    "task_name",
    (
        "Gate — Hindsight performs a read-only recall from this agent bank",
        "Gate — a real tool call round-trips through the router at the brain",
    ),
)
def test_guest_http_verification_gates_use_proxy_environment(task_name: str) -> None:
    tasks = yaml.safe_load((ROLE_ROOT / "tasks/verify.yml").read_text())
    verification = next(task for task in tasks if task["name"] == "Post-converge verification gate")
    gate = next(task for task in verification["block"] if task["name"] == task_name)

    assert gate.get("environment") == "{{ hermes_agent_guest_environment }}"
