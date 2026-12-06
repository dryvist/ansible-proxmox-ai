"""Verbatim upstream Hermes tool-schema snippets: MCP normalization half.

Companion to _pinned_sources_schema_tools.py / _pinned_sources_schema_node.py
(the schema-sanitizer walk), split over the repo's per-file token budget.
Fetched from github.com/NousResearch/hermes-agent at the pinned tag v0.23.5,
never hand-typed: every constant is upstream source EXACTLY as shipped, so a
version bump only ever edits these strings. Re-verify with
scripts/verify-pinned-patches.py when hermes_agent_version moves.

The sanitizer fragment is the sanitize path only (imports/helpers, the
tool-level walk and the node walk); the dispatch-time $ref resolution and the
reactive recovery strips are not on the free-form object patch's path.
"""

from __future__ import annotations


# tools/schema_sanitizer.py lines 8-59: module imports, logger, property-key
# and union constants, and the helpers the sanitize path closes over.
PINNED_SCHEMA_SANITIZER_HELPERS_SOURCE = r'''\
from __future__ import annotations

import copy
import logging
import re
from typing import Any, Callable
from urllib.parse import unquote

logger = logging.getLogger(__name__)

# Anthropic (and Bedrock/Vertex/Azure fronting it) reject property keys not matching this; one bad
# key anywhere in the tools array 400s the request (Cloudflare's MCP ships 61).
_PROP_KEY_RE = re.compile(r"^[a-zA-Z0-9_.-]{1,64}$")
_PROP_KEY_BAD_CHARS = re.compile(r"[^a-zA-Z0-9_.-]")
_UNION_KEYS = ("anyOf", "oneOf")
_UNION_META_KEYS = ("title", "description", "default", "examples")  # copied onto replacements


def _empty_object() -> dict:
    return {"type": "object", "properties": {}, "required": []}


def _rewrite(schema: Any, fn: Callable[[dict], Any]) -> Any:
    """Bottom-up map over a schema tree: lists/dicts recurse, then *fn* sees each dict."""
    if isinstance(schema, list):
        return [_rewrite(item, fn) for item in schema]
    if not isinstance(schema, dict):
        return schema
    return fn({k: _rewrite(v, fn) for k, v in schema.items()})


def sanitize_property_key(key: str) -> str:
    """Deterministically map an arbitrary property key to a conforming one."""
    return _PROP_KEY_BAD_CHARS.sub("_", key)[:64] or "param"


def _rename_property_keys(props: dict, path: str) -> dict[str, str]:
    """{original_key: conforming_key} for one properties dict (identity entries omitted).
    Deterministic (insertion order, numeric suffixes on collision) so the model-visible schema
    and the dispatch-time reverse map from the registry's original schema agree."""
    renames: dict[str, str] = {}
    taken = {k for k in props if _PROP_KEY_RE.match(k)}
    for key in (k for k in props if not _PROP_KEY_RE.match(k)):
        base = sanitize_property_key(key)
        candidate, i = base, 2
        while candidate in taken:
            candidate, i = base[: 64 - len(f"_{i}")] + f"_{i}", i + 1
        taken.add(candidate)
        renames[key] = candidate
        logger.debug("schema_sanitizer[%s]: renamed property key %r -> %r "
                     "(provider key-pattern compat)", path, key, candidate)
    return renames
'''


# tools/mcp_tool_schema.py lines 48-148: the MCP normalization stage —
# _rewrite_local_refs, _repair_object_shape and _normalize_mcp_input_schema.
# The module's other imports (ansi_strip, mcp_tool_common) serve functions
# outside this fragment and are not needed to run it.
PINNED_MCP_TOOL_SCHEMA_SOURCE = r'''\
_EMPTY_OBJECT_SCHEMA = {"type": "object", "properties": {}}


def _rewrite_local_refs(node):
    """Promote legacy ``definitions`` to ``$defs`` (Moonshot rejects the draft-07 form) — ONLY
    where it is a JSON Schema meta-keyword, never as a property NAME inside
    ``properties``/``patternProperties``: a parameter legitimately named ``definitions``
    rewritten to ``$defs`` would 400 the whole tool array (Anthropic/OpenAI forbid ``$`` in
    property names)."""
    if isinstance(node, list):
        return [_rewrite_local_refs(item) for item in node]
    if not isinstance(node, dict):
        return node
    normalized = {}
    for key, value in node.items():
        if key in ("properties", "patternProperties") and isinstance(value, dict):
            normalized[key] = {name: _rewrite_local_refs(schema) for name, schema in value.items()}
        else:
            normalized["$defs" if key == "definitions" else key] = _rewrite_local_refs(value)
    ref = normalized.get("$ref")
    if isinstance(ref, str) and ref.startswith("#/definitions/"):
        normalized["$ref"] = "#/$defs/" + ref[len("#/definitions/"):]
    return normalized


# Mapping-valued JSON Schema keywords: the value maps entry NAMES to schemas and is never a
# schema node itself. Repair must recurse into the map's values only (#110530).
_SCHEMA_MAP_KEYS = ("properties", "patternProperties", "$defs", "definitions", "dependentSchemas")


def _repair_object_shape(node, *, _object_root=False):
    """Recursively fill a missing object ``type``, ensure ``properties`` (so ``required``
    can't dangle) and prune ``required`` to names present in ``properties`` (Gemini 400s
    otherwise).

    A dict carrying ``required`` but declaring no ``properties`` and no ``type`` is NOT an
    object declaration — it is a *constraint fragment*, the JSON Schema idiom for "at least
    one of these keys must be present" (``allOf``/``oneOf``/``anyOf``/``if`` branches).
    Synthesising ``properties: {}`` for it prunes every name out of ``required``, so sibling
    branches collapse into identical always-true schemas; the enclosing ``oneOf`` then has
    two matches and can never be satisfied, making the tool permanently un-dispatchable while
    the server-side tool itself is fine. Only the parameters-schema ROOT still gets the
    dangling-``required`` repair (``_object_root``), because that is the single node handed
    to providers as the function's argument object.
    """
    if isinstance(node, list):
        return [_repair_object_shape(item) for item in node]
    if not isinstance(node, dict):
        return node
    repaired = {}
    for key, value in node.items():
        if key in _SCHEMA_MAP_KEYS and isinstance(value, dict):
            # A schema map (entry name -> schema), never a schema node itself: recursing over
            # the whole map would inject a bogus ``"type": "object"`` *entry* when one of its
            # keys is literally named ``properties``/``required`` (#110530).
            repaired[key] = {name: _repair_object_shape(schema) for name, schema in value.items()}
        else:
            repaired[key] = _repair_object_shape(value)
    # Constraint fragments are returned untouched: repairing them is what destroys them.
    if _object_root or "properties" in repaired or "type" in node:
        if not repaired.get("type") and ("properties" in repaired or "required" in repaired):
            repaired["type"] = "object"
        if repaired.get("type") == "object":
            if not isinstance(repaired.get("properties"), dict):
                repaired["properties"] = {}
            # Always a list: a missing/non-list ``required`` reads as ``null`` on strict
            # OpenAI-compatible backends (#56123); ``[]`` is valid everywhere (Gemini included).
            required = repaired.get("required")
            props = repaired.get("properties") or {}
            repaired["required"] = ([r for r in required if isinstance(r, str) and r in props]
                                    if isinstance(required, list) else [])
    return repaired


# Lazy (schema-cache registered) servers are available: the first real call spawns/connects them (#56832).
def _normalize_mcp_input_schema(schema: dict | None) -> dict:
    """Normalize MCP input schemas so one form is valid on OpenAI, Anthropic, Gemini and
    Moonshot. Order matters: ``definitions`` -> ``$defs``; nullable ``anyOf`` unions collapsed
    to the non-null branch (Anthropic rejects nullable branches; optionality lives in the
    parent's ``required``; the ``nullable: true`` hint is kept so runtime coercion can map a
    model-emitted ``"null"`` string to ``None``); same-typed const unions -> enum (AFTER the
    nullable strip); then object-shape repair.

    * Missing or ``null`` ``type`` on an object-shaped node is coerced to ``"object"`` (some servers omit
    it). See PR #4897. * When an ``object`` node lacks ``properties``, an empty ``properties`` dict is added
    so ``required`` entries don't dangle. * ``required`` arrays are pruned to only names that exist in
    ``properties``; otherwise Google AI Studio / Gemini 400s with ``property is not defined``. See PR #4651.
    * MCP/Pydantic optional fields commonly arrive as ``anyOf: [{...}, {"type": "null"}], default: null``.
    """
    if not schema:
        return dict(_EMPTY_OBJECT_SCHEMA)
    from tools.schema_sanitizer import collapse_const_unions, strip_nullable_unions
    normalized = _rewrite_local_refs(schema)
    normalized = strip_nullable_unions(normalized, keep_nullable_hint=True)
    normalized = collapse_const_unions(normalized)
    normalized = _repair_object_shape(normalized, _object_root=True)
    if not isinstance(normalized, dict):
        return dict(_EMPTY_OBJECT_SCHEMA)
    if normalized.get("type") == "object" and "properties" not in normalized:
        normalized = {**normalized, "properties": {}}
    return normalized
'''
