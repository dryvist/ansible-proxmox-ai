"""Locate installed collections using the same search paths as Ansible."""

import configparser
import os
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def _collections_paths() -> list[Path]:
    configured_paths = os.environ.get("ANSIBLE_COLLECTIONS_PATH") or os.environ.get(
        "ANSIBLE_COLLECTIONS_PATHS"
    )
    if configured_paths is None:
        config = configparser.ConfigParser()
        config.read(REPO_ROOT / "ansible.cfg")
        configured_paths = config.get("defaults", "collections_path", fallback="")
    paths = [Path(path).expanduser() for path in configured_paths.split(os.pathsep) if path]
    if paths:
        return paths
    return [Path.home() / ".ansible/collections", Path("/usr/share/ansible/collections")]


def hermes_collection_root() -> Path:
    """Return the installed jacobpevans.hermes collection root."""
    candidates = [
        root / "ansible_collections/jacobpevans/hermes" for root in _collections_paths()
    ]
    collection = next((root for root in candidates if root.is_dir()), None)
    if collection is None:
        raise FileNotFoundError(
            "jacobpevans.hermes is not installed on the configured collection paths; "
            "install requirements.yml before running collection behavior tests"
        )
    return collection


def hermes_role_root(role_name: str = "hermes_agent") -> Path:
    """Return a role from the installed jacobpevans.hermes dependency."""
    return hermes_collection_root() / "roles" / role_name
