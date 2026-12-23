"""Find roles and files of this repository and of the installed collections."""

from __future__ import annotations

from pathlib import Path

from ansible import constants

REPO_ROOT = Path(__file__).resolve().parents[1]
INSTALL_HINT = "Run `ansible-galaxy install -r requirements.yml`."


def collection_file(pattern: str) -> Path:
    """Return the first match of `<namespace>/<collection>/<path>` in Ansible's collection search path."""
    roots = [Path(root) / "ansible_collections" for root in constants.COLLECTIONS_PATHS]
    found = next((path for root in roots for path in sorted(root.glob(pattern))), None)
    if found is None:
        raise LookupError(f"{pattern} is in none of {', '.join(map(str, roots))}. {INSTALL_HINT}")
    return found


def role_dir(name: str) -> Path:
    """Return a role's folder: this repository first, then the installed collections. Takes a short or a full name."""
    local = REPO_ROOT / "roles" / name
    if local.is_dir():
        return local
    *collection, role = name.split(".")
    return collection_file(f"{'/'.join(collection) or '*/*'}/roles/{role}")
