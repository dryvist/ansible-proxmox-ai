"""Shared recursive mapping walker for configuration tests."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any


def walk_mappings(node: Any) -> Iterator[dict[str, Any]]:
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk_mappings(value)
    elif isinstance(node, list):
        for item in node:
            yield from walk_mappings(item)
