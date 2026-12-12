from __future__ import annotations

import json
from pathlib import Path

import pytest

from _collection_paths import _collections_paths

REPO_ROOT = Path(__file__).resolve().parents[2]
LANES_RELATIVE_PATH = Path(
    "ansible_collections/dryvist/homelab/roles/llm_roles/files/lanes.json"
)
MODEL_CATALOG_RELATIVE_PATH = Path(
    "ansible_collections/dryvist/homelab/roles/llm_model_catalog/files/model-catalog.json"
)
INSTALL_HINT = "Run `ansible-galaxy install -r requirements.yml`."


@pytest.fixture(scope="session")
def llm_lane_contract() -> dict[str, list[str]]:
    candidates = [root / LANES_RELATIVE_PATH for root in _collections_paths()]
    lanes_path = next((path for path in candidates if path.is_file()), None)
    if lanes_path is None:
        searched = ", ".join(str(path) for path in candidates)
        pytest.fail(
            f"Could not find homelab-contracts lanes.json at {searched}. {INSTALL_HINT}",
            pytrace=False,
        )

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
    candidates = [root / MODEL_CATALOG_RELATIVE_PATH for root in _collections_paths()]
    catalog_path = next((path for path in candidates if path.is_file()), None)
    if catalog_path is None:
        searched = ", ".join(str(path) for path in candidates)
        pytest.fail(
            "Could not find homelab-contracts model-catalog.json at "
            f"{searched}. {INSTALL_HINT}",
            pytrace=False,
        )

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
