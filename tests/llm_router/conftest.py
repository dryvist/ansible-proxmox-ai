from __future__ import annotations

import json

import pytest

from _collection_files import INSTALL_HINT, collection_file


@pytest.fixture(scope="session")
def llm_lane_contract() -> dict[str, list[str]]:
    lanes_path = collection_file("dryvist/homelab/roles/llm_roles/files/lanes.json")

    try:
        lanes = json.loads(lanes_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        pytest.fail(
            f"Could not read homelab-contracts lanes.json at {lanes_path}: {error}. {INSTALL_HINT}",
            pytrace=False,
        )
    if not isinstance(lanes, dict) or any(
        not isinstance(lanes.get(key), list)
        or not all(isinstance(name, str) for name in lanes[key])
        for key in ("vocabulary", "pending")
    ):
        pytest.fail(
            f"Invalid homelab-contracts lanes.json at {lanes_path}: "
            f"expected string lists for vocabulary and pending. {INSTALL_HINT}",
            pytrace=False,
        )
    return lanes


@pytest.fixture(scope="session")
def llm_model_catalog() -> list[dict]:
    catalog_path = collection_file("dryvist/homelab/roles/llm_model_catalog/files/model-catalog.json")

    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        pytest.fail(
            f"Could not read homelab-contracts model-catalog.json at {catalog_path}: "
            f"{error}. {INSTALL_HINT}",
            pytrace=False,
        )
    models = catalog.get("llm_model_catalog_models") if isinstance(catalog, dict) else None
    if not isinstance(models, list) or any(not isinstance(model, dict) for model in models):
        pytest.fail(
            f"Invalid homelab-contracts model-catalog.json at {catalog_path}: "
            "expected a list of model objects. "
            f"{INSTALL_HINT}",
            pytrace=False,
        )
    return models
