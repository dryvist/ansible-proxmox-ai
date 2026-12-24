"""What the readers of the vector store take from it.

LlamaIndex and the gateway's document search read the one admin key. The
gateway's memory sidecar gets a token for one collection instead.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
ROLES = REPO_ROOT / "roles"
GATEWAY_COMPOSE = ROLES / "agentgateway_docker" / "templates" / "docker-compose.yml.j2"


def _load_yaml(path: Path) -> dict[str, Any]:
    loaded = yaml.safe_load(path.read_text())
    assert isinstance(loaded, dict), f"{path} is not a mapping"
    return loaded


def _defaults(role: str) -> dict[str, Any]:
    """The role's defaults: main.yml, or every file of a defaults/main/ directory in name order."""
    base = ROLES / role / "defaults"
    files = sorted((base / "main").glob("*.yml")) if (base / "main").is_dir() else [base / "main.yml"]
    merged: dict[str, Any] = {}
    for path in files:
        merged.update(_load_yaml(path))
    return merged


def _local_llm_paths() -> list[Any]:
    domains = _load_yaml(REPO_ROOT / "inventory" / "group_vars" / "all" / "openbao_secrets" / "10-domains-identities.yml")
    return next(d for d in domains["_openbao_secrets_static_domains_identities"] if d["name"] == "local-llm")["paths"]


@pytest.mark.parametrize(
    ("role", "variable"),
    [
        ("llamaindex", "llamaindex_qdrant_api_key"),
        ("agentgateway_docker", "agentgateway_docker_qdrant_api_key"),
    ],
)
def test_key_consumer_reads_the_one_secret_field(role: str, variable: str) -> None:
    expression = _defaults(role)[variable]
    assert isinstance(expression, str)
    expression = expression.replace('"', "'")
    assert "bao_local_llm_secrets" in expression
    assert "['QDRANT_API_KEY']" in expression
    assert "lookup(" not in expression, f"{role}.{variable} must not read a second source"


def test_the_one_secret_field_is_fetched_exactly_once() -> None:
    paths = [p if isinstance(p, str) else p.get("path") for p in _local_llm_paths()]
    assert paths.count("ai/qdrant") == 1


def test_memory_mcp_secret_path_is_optional_until_published() -> None:
    scoped_paths = [p for p in _local_llm_paths() if isinstance(p, dict) and p.get("path") == "ai/mcp/qdrant"]
    assert scoped_paths == [{"path": "ai/mcp/qdrant", "optional": True}]


def test_memory_sidecar_writes_the_trusted_collection() -> None:
    defaults = _defaults("agentgateway_docker")
    assert defaults["agentgateway_docker_qdrant_mcp_collection"] == "agent_memories"
    expression = defaults["agentgateway_docker_qdrant_memory_mcp_api_key"]
    assert "qdrant_docker_memory_mcp_jwt" in expression
    assert "QDRANT_MEMORY_MCP_JWT" in expression
    assert "QDRANT_API_KEY" not in expression
    compose = GATEWAY_COMPOSE.read_text()
    assert 'QDRANT_API_KEY: "{{ agentgateway_docker_qdrant_memory_mcp_api_key }}"' in compose
    assert 'QDRANT_READ_ONLY: "true"' not in compose
    # The /memory route renders while `memory` is in the MCP catalog, whose
    # entry is gated on the memory key.
    catalog = (ROLES / "agentgateway_docker" / "defaults" / "main" / "18-mcp-catalog.yml").read_text()
    assert "agentgateway_docker_qdrant_memory_mcp_api_key | length > 0" in catalog


def test_shared_sidecar_cache_exists_for_either_qdrant_consumer() -> None:
    volume_gate = GATEWAY_COMPOSE.read_text().rsplit("{% if", 1)[-1].split("{% endif %}", 1)[0]
    assert "agentgateway_docker_qdrant_memory_mcp_api_key | length > 0" in volume_gate
    assert "agentgateway_docker_qdrant_api_key | length > 0" in volume_gate
    assert "volumes:\n  mcp_qdrant_cache:" in volume_gate
