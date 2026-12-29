"""Read role defaults and templates for repository contract tests."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

_CONCAT_RE = re.compile(r"^\{\{\s*([\w\s+]+?)\s*\}\}$")
_JINJA_INCLUDE_RE = re.compile(r"^[ \t]*\{%-?\s*include\s+'([^']+)'\s*-?%\}[ \t]*$", re.MULTILINE)


def resolve_list_concat(merged: dict) -> dict:
    """Resolve whole-value Jinja list concatenations when each part is data."""
    for key, value in list(merged.items()):
        if not isinstance(value, str):
            continue
        match = _CONCAT_RE.match(value)
        if not match:
            continue
        parts = [part.strip() for part in match.group(1).split("+")]
        if all(part in merged and isinstance(merged[part], list) for part in parts):
            merged[key] = [item for part in parts for item in merged[part]]
    return merged


def role_defaults(role_root: Path) -> dict:
    """Merge a role's split defaults in filename order."""
    merged: dict = {}
    for path in sorted((role_root / "defaults" / "main").glob("*.yml")):
        merged.update(yaml.safe_load(path.read_text()) or {})
    return resolve_list_concat(merged)


def template_text(role_root: Path, name: str) -> str:
    """Read a template with each literal Jinja include spliced in."""
    text = (role_root / "templates" / name).read_text()
    return _JINJA_INCLUDE_RE.sub(lambda match: template_text(role_root, match.group(1)), text)
