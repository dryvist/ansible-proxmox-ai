"""Render the Browser Use Chromium unit for isolated and ordinary guests."""

from __future__ import annotations

import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROLE_ROOT = Path(__file__).resolve().parents[2] / "roles/hermes_agent"
TEMPLATE_NAME = "hermes-browser-use-chromium.service.j2"
PROXY_URL = "http://proxy.example.test:3128"
PROXY_ENVIRONMENT = {
    "http_proxy": PROXY_URL,
    "https_proxy": PROXY_URL,
    "no_proxy": "localhost,127.0.0.1,::1",
    "HTTP_PROXY": PROXY_URL,
    "HTTPS_PROXY": PROXY_URL,
    "NO_PROXY": "localhost,127.0.0.1,::1",
}


def _render_chromium_unit(proxy_environment: dict[str, str]) -> str:
    env = Environment(
        autoescape=False,
        loader=FileSystemLoader(ROLE_ROOT / "templates"),
        undefined=StrictUndefined,
    )
    env.filters["to_json"] = json.dumps
    env.filters["comment"] = lambda value: "\n".join(
        f"# {line}" for line in str(value).splitlines()
    )
    return env.get_template(TEMPLATE_NAME).render(
        ansible_managed="managed by test",
        hermes_agent_user="hermes",
        hermes_agent_home="/home/hermes",
        hermes_agent_chromium_executable="/usr/bin/chromium",
        hermes_agent_browser_args=["--no-sandbox"],
        hermes_agent_browser_use_cdp_port=9222,
        hermes_agent_browser_use_home="/home/hermes/.browser-use",
        hermes_agent_proxy_environment=proxy_environment,
    )


def test_isolated_guest_chromium_uses_proxy_environment_and_flags() -> None:
    unit = _render_chromium_unit(PROXY_ENVIRONMENT)

    for key, value in PROXY_ENVIRONMENT.items():
        assert f'Environment="{key}={value}"' in unit
    assert f"--proxy-server={PROXY_URL}" in unit
    assert "--proxy-bypass-list=localhost;127.0.0.1;::1" in unit


def test_non_isolated_guest_with_empty_proxy_environment_has_no_proxy_flags() -> None:
    unit = _render_chromium_unit({})

    assert not any(f'Environment="{key}=' in unit for key in PROXY_ENVIRONMENT)
    assert "--proxy-server=" not in unit
    assert "--proxy-bypass-list=" not in unit
