"""Dify images follow the app release while retaining the deployed Weaviate pin."""

import re

from _defaults import load_defaults


def test_dify_images_follow_upstream_except_deployed_weaviate():
    defaults = load_defaults()
    assert re.fullmatch(
        r"langgenius/dify-api:\d+\.\d+\.\d+", defaults["dify_docker_api_image"]
    )
    app_version = defaults["dify_docker_api_image"].rsplit(":", 1)[1]

    assert defaults["dify_docker_web_image"] == f"langgenius/dify-web:{app_version}"
    assert defaults["dify_docker_plugin_daemon_image"].startswith(
        "langgenius/dify-plugin-daemon:"
    )
    assert defaults["dify_docker_plugin_daemon_image"].endswith("-local")
    # Upstream keeps the code sandbox on its independent 0.2.15 pin.
    assert defaults["dify_docker_sandbox_image"] == "langgenius/dify-sandbox:0.2.15"
    assert defaults["dify_docker_weaviate_image"] == "cr.weaviate.io/semitechnologies/weaviate:1.40.3"
    assert defaults["dify_docker_agent_backend_image"] == (
        f"langgenius/dify-agent-backend:{app_version}"
    )
    assert defaults["dify_docker_local_sandbox_image"] == (
        f"langgenius/dify-agent-local-sandbox:{app_version}"
    )


def test_infrastructure_images_are_pinned():
    defaults = load_defaults()

    assert defaults["dify_docker_postgres_image"] == (
        "postgres:15-alpine@sha256:71280c83ff4f237f613c69f706729310e1ab65f70f6c06824bc53ba6b7480875"
    )
    assert re.fullmatch(
        r"redis:8-alpine@sha256:[0-9a-f]{64}", defaults["dify_docker_redis_image"]
    )
    assert re.fullmatch(
        r"nginx:1\.31-alpine@sha256:[0-9a-f]{64}", defaults["dify_docker_nginx_image"]
    )
    assert defaults["dify_docker_ssrf_proxy_image"] == (
        "ubuntu/squid:latest@sha256:6a097f68bae708cedbabd6188d68c7e2e7a38cedd05a176e1cc0ba29e3bbe029"
    )
