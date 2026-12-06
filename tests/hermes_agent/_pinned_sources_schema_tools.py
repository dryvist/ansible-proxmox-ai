"""Verbatim upstream Hermes schema-sanitizer snippets: tool-level walk.

Split from _pinned_sources_schema.py over the repo's per-file token budget;
the node walk lives in _pinned_sources_schema_node.py. Verbatim v0.23.5
tools/schema_sanitizer.py lines 133-267: sanitize_tool_schemas through
collapse_const_unions, the functions the MCP normalization stage imports and
the per-tool sanitize path runs. Refresh on a version bump, never hand-edit.
"""

from __future__ import annotations


PINNED_SCHEMA_TOOL_SANITIZE_SOURCE = r'''\
def sanitize_tool_schemas(tools: list[dict]) -> list[dict]:
    """Deep-copied ``tools`` (OpenAI format) with sanitized parameter schemas; safe to mutate."""
    return [_sanitize_single_tool(tool) for tool in tools] if tools else tools


def _sanitize_single_tool(tool: dict) -> dict:
    out = copy.deepcopy(tool)
    fn = out.get("function") if isinstance(out, dict) else None
    if not isinstance(fn, dict):
        return out
    params = fn.get("parameters")
    if not isinstance(params, dict):  # missing / non-dict → minimal valid shape
        fn["parameters"] = _empty_object()
        return out
    name = fn.get("name", "<tool>")
    top = _sanitize_node(params, path=name)
    top = top if isinstance(top, dict) else {}  # guarantee an object with properties on top
    top["type"] = "object"
    if not isinstance(top.get("properties"), dict):
        top["properties"] = {}
    if not isinstance(top.get("required"), list):
        top["required"] = []
    # The recursive pass only handles array-form ``type: [X, "null"]``; collapse anyOf unions
    # here, keeping ``nullable: true`` so ``tools.arg_coercion._schema_allows_null`` still coerces.
    top = strip_nullable_unions(top, keep_nullable_hint=True)
    top = _strip_top_level_combinators(top, path=name)
    fn["parameters"] = _strip_ref_siblings(top)
    return out


_REF_FORBIDDEN_SIBLINGS = frozenset({"default"})  # strict validators reject these beside ``$ref``


def _strip_ref_siblings(node: Any) -> Any:
    """Recursively drop forbidden siblings of ``$ref`` (Fireworks rejects ``default`` there)."""
    def strip(out: dict) -> dict:
        for key in _REF_FORBIDDEN_SIBLINGS if "$ref" in out else ():
            out.pop(key, None)
        return out
    return _rewrite(node, strip)


_TOP_LEVEL_FORBIDDEN_KEYS = ("allOf", "anyOf", "oneOf", "enum", "not")


def _strip_top_level_combinators(params: dict, *, path: str = "<tool>") -> dict:
    """Drop combinators from the TOP level only (Codex rejects them there). They are usually
    conditional-required hints, so validity is unchanged (handlers re-validate); nested ones
    stay."""
    if not isinstance(params, dict):
        return params
    out = dict(params)
    for key in [k for k in _TOP_LEVEL_FORBIDDEN_KEYS if k in out]:
        logger.debug("schema_sanitizer[%s]: stripped top-level %r combinator "
                     "from tool parameters (strict-backend compat)", path, key)
        del out[key]
    return out


def _is_null_branch(item: Any) -> bool:
    return isinstance(item, dict) and item.get("type") == "null"


def _carry_union_meta(outer: dict, replacement: dict, *, skip_default_on_ref: bool) -> None:
    """Copy outer-union metadata onto *replacement* where absent (``default`` is illegal beside
    ``$ref`` on strict backends, hence ``skip_default_on_ref``)."""
    for meta_key in _UNION_META_KEYS:
        if meta_key in outer and meta_key not in replacement and not (
                skip_default_on_ref and meta_key == "default" and "$ref" in replacement):
            replacement[meta_key] = outer[meta_key]


def strip_nullable_unions(schema: Any, *, keep_nullable_hint: bool = True) -> Any:
    """Collapse ``anyOf``/``oneOf`` nullable unions (MCP/Pydantic optional fields) to the single
    non-null branch: Anthropic rejects the null branch and optionality already lives in the parent's
    ``required``. Only when a null branch was dropped AND exactly one non-null branch survives.
    ``keep_nullable_hint`` sets ``nullable: true`` for runtime ``"null"`` → ``None`` coercion."""
    def collapse(stripped: dict) -> Any:
        for key in _UNION_KEYS:
            variants = stripped.get(key)
            if not isinstance(variants, list):
                continue
            non_null = [item for item in variants if not _is_null_branch(item)]
            if len(non_null) == 1 and len(non_null) != len(variants):
                replacement = dict(non_null[0]) if isinstance(non_null[0], dict) else {}
                if keep_nullable_hint:
                    replacement.setdefault("nullable", True)
                _carry_union_meta(stripped, replacement, skip_default_on_ref=True)
                return _rewrite(replacement, collapse)  # the survivor may itself be a union
        return stripped
    return _rewrite(schema, collapse)


_CONST_PRIMITIVE_TYPES: dict[type, str] = {
    bool: "boolean", int: "integer", float: "number", str: "string"}


def _const_branch_type(branch: Any) -> str | None:
    """Primitive JSON-Schema type of a pure ``const`` branch (declared ``type``, if any, must match;
    only ``title``/``description`` may accompany it), else None."""
    if not isinstance(branch, dict) or "const" not in branch \
            or set(branch) - {"const", "type", "title", "description"}:
        return None
    # ``type(value)`` lookup (not isinstance): bool is a subclass of int.
    json_type = _CONST_PRIMITIVE_TYPES.get(type(branch["const"]))
    return json_type if branch.get("type") in (None, json_type) else None


def collapse_const_unions(schema: Any) -> Any:
    """Collapse ``anyOf``/``oneOf`` unions of same-typed consts (Rust/TS MCP servers emit
    ``{"anyOf": [{"const": "red"}, {"const": "green"}]}``) to ``enum``; ported from block/goose
    ``tool_schema_normalize.rs`` (Apache-2.0). Only when EVERY non-null branch is a pure ``const``
    of one primitive type (``bool`` never merges with ``integer``); one ``{"type": "null"}`` branch
    is tolerated as ``nullable: true``. Branch order kept; outer metadata carried; input never
    mutated."""
    def collapse(out: dict) -> Any:
        for key in _UNION_KEYS:
            variants = out.get(key)
            if not isinstance(variants, list) or not variants:
                continue
            null_branches = [i for i in variants if _is_null_branch(i) and "const" not in i]
            const_branches = [item for item in variants if item not in null_branches]
            if len(null_branches) > 1 or not const_branches:
                continue
            branch_types = {_const_branch_type(item) for item in const_branches}
            if len(branch_types) != 1 or None in branch_types:
                continue
            replacement: dict = {
                "type": branch_types.pop(), "enum": [item["const"] for item in const_branches]}
            if null_branches:
                replacement["nullable"] = True
            _carry_union_meta(out, replacement, skip_default_on_ref=False)
            return replacement
        return out
    return _rewrite(schema, collapse)
'''
