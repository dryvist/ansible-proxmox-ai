"""Free-form object tool parameters stay fillable on schema-enforcing lanes.

The pinned release adds an empty ``properties: {}`` to free-form object
parameters in both schema stages; a lane that enforces the schema reads that
map as "no fields" and sends ``{}`` on every call. This applies the role's
patches_freeform_object.yml to the verbatim v0.23.5 upstream fragments
(_pinned_sources_schema*.py) the way a converge does, then runs the patched
two-stage path — MCP normalization followed by sanitize_tool_schemas — so the
assertions exercise the real shipped code, not a restatement of it.
"""

from __future__ import annotations

import re
import sys
import types
from pathlib import Path

import pytest
import yaml
from jinja2 import Environment

from _pinned_sources_schema import (
    PINNED_MCP_TOOL_SCHEMA_SOURCE,
    PINNED_SCHEMA_SANITIZER_HELPERS_SOURCE,
)
from _pinned_sources_schema_node import PINNED_SCHEMA_NODE_WALK_SOURCE
from _pinned_sources_schema_tools import PINNED_SCHEMA_TOOL_SANITIZE_SOURCE
from _role_files import role_tasks

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "hermes_agent"
PATCH_FILE = ROLE_ROOT / "tasks" / "patches_freeform_object.yml"

HELPER_TASK = "Add the free-form object marker helper to the schema sanitizer"
WALK_TASK = "Mark free-form object properties in the sanitizer walk"
MCP_TASK = "Mark free-form MCP parameters before normalization adds the empty map"
GUARD_TASK = "Validate every free-form object patch anchor before changing source"
READBACK_TASK = "Assert the free-form object marker landed in both schema stages"

# The sanitize path in upstream order: helpers, tool-level walk, node walk.
SANITIZER_SOURCE = "\n\n".join((
    PINNED_SCHEMA_SANITIZER_HELPERS_SOURCE,
    PINNED_SCHEMA_TOOL_SANITIZE_SOURCE,
    PINNED_SCHEMA_NODE_WALK_SOURCE,
))


@pytest.fixture(autouse=True)
def _restore_sys_modules():
    yield
    for name in ("tools", "tools.schema_sanitizer", "tools.mcp_tool_schema"):
        sys.modules.pop(name, None)


def _tasks() -> list[dict]:
    return yaml.safe_load(PATCH_FILE.read_text())


def _task(name: str) -> dict:
    return next(task for task in _tasks() if task.get("name") == name)


def _apply_replace(source: str, config: dict) -> tuple[str, int]:
    return re.subn(config["regexp"], config["replace"], source, flags=re.MULTILINE)


def _apply_block(source: str, config: dict) -> tuple[str, bool]:
    """One blockinfile pass: insert between markers at insertbefore, or replace
    an existing marked block in place — a second pass with the same block
    changes nothing."""
    marker = config.get("marker", "# {mark} ANSIBLE MANAGED BLOCK")
    begin = marker.replace("{mark}", "BEGIN")
    end = marker.replace("{mark}", "END")
    body = [begin, *config["block"].splitlines(), end]
    lines = source.splitlines(keepends=True)
    if lines and not lines[-1].endswith("\n"):
        lines[-1] += "\n"
    starts = [i for i, line in enumerate(lines) if line.rstrip("\n") == begin]
    if starts:
        stop = next(i for i, line in enumerate(lines) if line.rstrip("\n") == end)
        patched = lines[:starts[0]] + [f"{line}\n" for line in body] + lines[stop + 1:]
    else:
        matches = [i for i, line in enumerate(lines) if re.search(config["insertbefore"], line)]
        index = matches[-1] if matches else len(lines)
        patched = lines[:index] + [f"{line}\n" for line in body] + lines[index:]
    text = "".join(patched)
    return text, text != source


def _apply_patches(sanitizer_source: str, mcp_source: str) -> tuple[str, str, tuple[int, int]]:
    sanitizer_source, _ = _apply_block(
        sanitizer_source, _task(HELPER_TASK)["ansible.builtin.blockinfile"])
    sanitizer_source, walk_count = _apply_replace(
        sanitizer_source, _task(WALK_TASK)["ansible.builtin.replace"])
    mcp_source, mcp_count = _apply_replace(
        mcp_source, _task(MCP_TASK)["ansible.builtin.replace"])
    return sanitizer_source, mcp_source, (walk_count, mcp_count)


def _modules(sanitizer_source: str, mcp_source: str):
    """Exec both sources as the upstream module names: the MCP stage imports
    the sanitizer lazily by its real path, so the patched helper resolves the
    same way it does on the guest."""
    package = types.ModuleType("tools")
    package.__path__ = []
    sanitizer = types.ModuleType("tools.schema_sanitizer")
    mcp = types.ModuleType("tools.mcp_tool_schema")
    exec(compile(sanitizer_source, "tools/schema_sanitizer.py", "exec"), sanitizer.__dict__)  # noqa: S102
    sys.modules["tools"] = package
    sys.modules["tools.schema_sanitizer"] = sanitizer
    exec(compile(mcp_source, "tools/mcp_tool_schema.py", "exec"), mcp.__dict__)  # noqa: S102
    sys.modules["tools.mcp_tool_schema"] = mcp
    return sanitizer, mcp


def _two_stage_props(sanitizer, mcp) -> dict:
    normalized = mcp._normalize_mcp_input_schema({
        "type": "object",
        "properties": {
            "arguments": {"type": "object", "description": "x"},
            "sealed": {"type": "object", "additionalProperties": False},
        },
    })
    tool = {"type": "function",
            "function": {"name": "t", "description": "d", "parameters": normalized}}
    return sanitizer.sanitize_tool_schemas([tool])[0]["function"]["parameters"]["properties"]


def test_freeform_arguments_stay_fillable_through_both_stages() -> None:
    sanitizer_source, mcp_source, _ = _apply_patches(SANITIZER_SOURCE, PINNED_MCP_TOOL_SCHEMA_SOURCE)
    sanitizer, mcp = _modules(sanitizer_source, mcp_source)
    props = _two_stage_props(sanitizer, mcp)
    assert props["arguments"]["additionalProperties"] is True
    assert props["arguments"]["properties"] == {}
    assert props["sealed"]["additionalProperties"] is False


def test_the_pinned_release_alone_reads_as_no_fields() -> None:
    """Falsifier: without the patch the free-form parameter reaches the lane as
    an empty properties map and nothing else — the shape a schema-enforcing
    lane can only fill with {}."""
    sanitizer, mcp = _modules(SANITIZER_SOURCE, PINNED_MCP_TOOL_SCHEMA_SOURCE)
    props = _two_stage_props(sanitizer, mcp)
    assert "additionalProperties" not in props["arguments"]
    assert props["arguments"]["properties"] == {}


def test_applying_the_patch_twice_changes_nothing() -> None:
    first_sanitizer, first_mcp, counts = _apply_patches(SANITIZER_SOURCE, PINNED_MCP_TOOL_SCHEMA_SOURCE)
    assert counts == (1, 1)
    second_sanitizer, second_mcp, counts = _apply_patches(first_sanitizer, first_mcp)
    assert counts == (0, 0)
    assert second_sanitizer == first_sanitizer
    assert second_mcp == first_mcp


def _assert_allows(task_name: str, sanitizer_text: str, mcp_text: str, suffix: str) -> bool:
    conditions = _task(task_name)["ansible.builtin.assert"]["that"]
    context = {
        f"hermes_agent_freeform_sanitizer_{suffix}": sanitizer_text,
        f"hermes_agent_freeform_mcp_{suffix}": mcp_text,
    }
    environment = Environment(autoescape=False)
    return all(environment.compile_expression(condition)(**context) for condition in conditions)


def test_preflight_accepts_only_wholly_original_or_patched_sources() -> None:
    patched_sanitizer, patched_mcp, _ = _apply_patches(SANITIZER_SOURCE, PINNED_MCP_TOOL_SCHEMA_SOURCE)
    assert _assert_allows(GUARD_TASK, SANITIZER_SOURCE, PINNED_MCP_TOOL_SCHEMA_SOURCE, "text")
    assert _assert_allows(GUARD_TASK, patched_sanitizer, patched_mcp, "text")
    # A helper without its call sites, or one patched stage beside a pristine
    # one, is a partial apply the preflight must stop before touching source.
    helper_only, _ = _apply_block(SANITIZER_SOURCE, _task(HELPER_TASK)["ansible.builtin.blockinfile"])
    assert not _assert_allows(GUARD_TASK, helper_only, PINNED_MCP_TOOL_SCHEMA_SOURCE, "text")
    assert not _assert_allows(GUARD_TASK, patched_sanitizer, PINNED_MCP_TOOL_SCHEMA_SOURCE, "text")


def test_readback_asserts_pass_on_the_patched_sources() -> None:
    patched_sanitizer, patched_mcp, _ = _apply_patches(SANITIZER_SOURCE, PINNED_MCP_TOOL_SCHEMA_SOURCE)
    assert _assert_allows(READBACK_TASK, patched_sanitizer, patched_mcp, "readback")
    assert not _assert_allows(READBACK_TASK, SANITIZER_SOURCE, PINNED_MCP_TOOL_SCHEMA_SOURCE, "readback")


def test_the_patch_is_included_in_the_role_and_restarts_the_gateway() -> None:
    """A patch file nothing includes is a file that never runs."""
    names = [task.get("name") for task in role_tasks(ROLE_ROOT)]
    for name in (HELPER_TASK, WALK_TASK, MCP_TASK):
        assert names.count(name) == 1
        assert _task(name)["notify"] == "Restart hermes-gateway"


if __name__ == "__main__":
    test_freeform_arguments_stay_fillable_through_both_stages()
    test_the_pinned_release_alone_reads_as_no_fields()
    test_applying_the_patch_twice_changes_nothing()
    test_preflight_accepts_only_wholly_original_or_patched_sources()
    test_readback_asserts_pass_on_the_patched_sources()
    test_the_patch_is_included_in_the_role_and_restarts_the_gateway()
    print("all checks passed")