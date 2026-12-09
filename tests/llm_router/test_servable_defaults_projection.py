"""Served ids and client ids project from the real servable defaults."""

from pathlib import Path

from jinja2 import StrictUndefined
from jinja2.nativetypes import NativeEnvironment
import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
SERVABLE_DEFAULTS = (
    REPO_ROOT / "roles/llm_router/defaults/main/50-servable.yml"
)


def _render_default(expression: str, **context):
    return NativeEnvironment(undefined=StrictUndefined).from_string(expression).render(
        **context
    )


def test_served_ids_fall_back_to_client_ids_from_registry_projection() -> None:
    defaults = yaml.safe_load(SERVABLE_DEFAULTS.read_text(encoding="utf-8"))
    registry = [
        {
            "client_model_id": "fixture-client-id-1",
            "upstream_model_id": "fixture-upstream-id-1",
            "servable": True,
            "tier": "local-large",
        },
        {
            "client_model_id": "fixture-client-id-2",
            "upstream_model_id": None,
            "servable": True,
            "tier": "local-large",
        },
        {
            "client_model_id": "fixture-client-id-3",
            "servable": True,
            "tier": "local-large",
        },
        {
            "client_model_id": "fixture-disabled-id",
            "upstream_model_id": "fixture-disabled-upstream-id",
            "servable": False,
            "tier": "local-large",
        },
        {
            "client_model_id": "fixture-other-tier-id",
            "upstream_model_id": "fixture-other-tier-upstream-id",
            "servable": True,
            "tier": "vllm",
        },
    ]
    servable_entries = _render_default(
        defaults["_llm_router_servable_entries"],
        llm_router_registry_enabled=registry,
    )
    projection_context = {"_llm_router_servable_entries": servable_entries}

    assert _render_default(
        defaults["_llm_router_servable_served_ids"], **projection_context
    ) == [
        "fixture-upstream-id-1",
        "fixture-client-id-2",
        "fixture-client-id-3",
    ]
    assert _render_default(
        defaults["_llm_router_servable_models_source"], **projection_context
    ) == [
        "fixture-client-id-1",
        "fixture-client-id-2",
        "fixture-client-id-3",
    ]
