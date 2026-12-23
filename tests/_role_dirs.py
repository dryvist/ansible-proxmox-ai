"""Find a role in this repository or in an installed collection."""

from __future__ import annotations

from pathlib import Path

from ansible import constants

REPO_ROOT = Path(__file__).resolve().parents[1]


def role_dir(name: str) -> Path:
    """Return the folder of a role; a role of this repository comes first."""
    local = REPO_ROOT / "roles" / name
    if local.is_dir():
        return local
    installed = [
        role
        for root in constants.COLLECTIONS_PATHS
        for role in sorted(Path(root).expanduser().glob(f"ansible_collections/*/*/roles/{name}"))
    ]
    assert installed, f"role {name}: run `ansible-galaxy install -r requirements.yml`"
    return installed[0]
