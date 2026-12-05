"""Check Hermes role patch anchors against the exact pinned upstream tag."""

from __future__ import annotations

import base64
import os
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pytest
import yaml
from ansible.plugins.filter.core import FilterModule
from jinja2 import Environment, StrictUndefined
from jinja2.nativetypes import NativeEnvironment

from _patched_sources import _apply_runtime_patch, _replace_task
from _role_files import role_tasks, role_tasks_with_sources


REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "hermes_agent"
VERSION_FILE = ROLE_ROOT / "defaults/main/10-installer-and-bundles.yml"
INSTALL_DIR_NAME = "hermes_agent_install_dir"

# These checks compare files installed in a role-created venv with the source
# tree. The source checkout used here intentionally has no provisioned venv.
ALLOWLISTED_TASKS = {
    (
        "patches_verify.yml",
        "Locate any installed copy of a patched module inside the Hermes venv",
    ): "Checks venv site-packages layout absent from an upstream source checkout.",
    (
        "patches_verify.yml",
        "Checksum the patched source the assertions above just verified",
    ): "Reads installed venv checksums unavailable in the upstream source checkout.",
    (
        "patches_verify.yml",
        "Fail when the patched source is not the code the daemon imports",
    ): "Consumes the allowlisted venv find/stat results rather than source text.",
}


def _flat_patch_tasks() -> list[dict[str, Any]]:
    """Use the repository's normal task expansion and preserve its provenance."""
    flat = role_tasks(ROLE_ROOT, "pinned_patches.yml")
    sourced = role_tasks_with_sources(ROLE_ROOT, "pinned_patches.yml")
    assert [task for task, _ in sourced] == flat
    return flat


_SOURCED_TASKS = role_tasks_with_sources(ROLE_ROOT, "pinned_patches.yml")
_FLAT_TASKS = _flat_patch_tasks()
_TASK_CASES = tuple(
    (source_file, task.get("name", f"unnamed task {index}"))
    for index, (task, source_file) in enumerate(_SOURCED_TASKS)
)


@dataclass
class TaskOutcome:
    status: str
    detail: str = ""


@dataclass
class AuditResult:
    outcomes: dict[tuple[str, str], TaskOutcome] = field(default_factory=dict)
    failure: str | None = None

    @property
    def evaluated(self) -> int:
        return sum(outcome.status == "evaluated" for outcome in self.outcomes.values())

    @property
    def allowlisted(self) -> int:
        return sum(outcome.status == "allowlisted" for outcome in self.outcomes.values())

    @property
    def already_upstream(self) -> int:
        return sum(outcome.status == "already upstream" for outcome in self.outcomes.values())


class TaskCheckError(AssertionError):
    """A task could not be checked against its corresponding source file."""


def _native_environment() -> NativeEnvironment:
    env = NativeEnvironment(autoescape=False, undefined=StrictUndefined)
    env.filters.update(FilterModule().filters())
    return env


def _render_native(value: Any, context: dict[str, Any]) -> Any:
    if not isinstance(value, str) or ("{{" not in value and "{%" not in value):
        return value
    return _native_environment().from_string(value).render(**context)


def _render_tree(value: Any, context: dict[str, Any]) -> Any:
    if isinstance(value, dict):
        return {key: _render_tree(item, context) for key, item in value.items()}
    if isinstance(value, list):
        return [_render_tree(item, context) for item in value]
    return _render_native(value, context)


def _render_text(value: Any, context: dict[str, Any]) -> str:
    if not isinstance(value, str):
        raise TaskCheckError(f"expected a string template, got {type(value).__name__}")
    env = Environment(autoescape=False, undefined=StrictUndefined)
    env.filters.update(FilterModule().filters())
    return env.from_string(value).render(**context)


def _source_paths(value: Any, local_paths: dict[str, set[str]], register_paths: dict[str, list[str]]) -> set[str]:
    if not isinstance(value, str):
        return set()
    paths: set[str] = set()
    words = set(re.findall(r"\b[A-Za-z_]\w*\b", value))
    for name in words:
        paths.update(local_paths.get(name, set()))
        if name not in register_paths:
            continue
        indexed = re.findall(rf"\b{re.escape(name)}\.results\s*\[\s*(\d+)\s*\]", value)
        if indexed:
            for item in indexed:
                index = int(item)
                if index < len(register_paths[name]):
                    paths.add(register_paths[name][index])
        else:
            paths.update(register_paths[name])
    return paths


def _assertion_paths(
    expression: Any,
    local_paths: dict[str, set[str]],
    register_paths: dict[str, list[str]],
) -> list[str]:
    return sorted(_source_paths(expression, local_paths, register_paths))


def _mapped_source_path(path_template: Any, context: dict[str, Any], install_dir: str) -> str:
    path = _render_native(path_template, context)
    if not isinstance(path, str):
        raise TaskCheckError(f"path rendered as {type(path).__name__}, expected text")
    prefix = install_dir.rstrip("/") + "/"
    if not path.startswith(prefix):
        raise TaskCheckError(
            f"cannot map task path {path!r}: expected role install-dir prefix {prefix!r}"
        )
    relative = path[len(prefix) :]
    if not relative or Path(relative).is_absolute() or ".." in Path(relative).parts:
        raise TaskCheckError(f"unsafe or empty upstream-relative path {relative!r}")
    return relative


def _read_source(upstream: Path, relative: str, contents: dict[str, str]) -> str:
    if relative not in contents:
        source = upstream / relative
        try:
            contents[relative] = source.read_text()
        except OSError as exc:
            raise TaskCheckError(f"upstream file {relative} cannot be read: {exc}") from exc
    return contents[relative]


def _register_slurp(
    task: dict[str, Any],
    source_file: str,
    context: dict[str, Any],
    upstream: Path,
    install_dir: str,
    contents: dict[str, str],
    register_paths: dict[str, list[str]],
) -> str:
    config = task["ansible.builtin.slurp"]
    register = task.get("register")
    if not isinstance(register, str):
        raise TaskCheckError("slurp task is missing a register name")
    loop = task.get("loop")
    loop_items = loop if isinstance(loop, list) else [None]
    results = []
    paths = []
    for item in loop_items:
        local = dict(context)
        if item is not None:
            local["item"] = _render_native(item, context)
        rendered_src = _render_native(config.get("src"), local)
        relative = _mapped_source_path(rendered_src, local, install_dir)
        source = _read_source(upstream, relative, contents)
        paths.append(relative)
        results.append({"content": base64.b64encode(source.encode()).decode(), "source": relative})
    register_paths[register] = paths
    context["_register_paths"] = register_paths
    context[register] = {"results": results} if loop is not None else results[0]
    return ", ".join(paths)


def _render_task_vars(
    task: dict[str, Any], context: dict[str, Any], register_paths: dict[str, list[str]]
) -> tuple[dict[str, Any], dict[str, set[str]]]:
    local = dict(context)
    local["_register_paths"] = register_paths
    source_vars: dict[str, set[str]] = {}
    for name, value in task.get("vars", {}).items():
        source_vars[name] = _source_paths(value, source_vars, register_paths)
        local[name] = _render_tree(value, local)
    return local, source_vars


def _run_assert(
    task: dict[str, Any],
    source_file: str,
    context: dict[str, Any],
    source_vars: dict[str, set[str]],
    register_paths: dict[str, list[str]],
) -> str:
    that = task["ansible.builtin.assert"].get("that", [])
    assertions = that if isinstance(that, list) else [that]
    for expression in assertions:
        rendered = _render_native("{{ " + str(expression) + " }}", context)
        if not bool(rendered):
            paths = _assertion_paths(expression, source_vars, register_paths)
            path_text = ", ".join(paths) if paths else "<source path not resolved>"
            raise TaskCheckError(
                f"assertion failed in {source_file}: task {task.get('name')!r}; "
                f"upstream path {path_text}; expression: {expression}"
            )
    paths = _assertion_paths(" ".join(map(str, assertions)), source_vars, register_paths)
    return ", ".join(paths) if paths else "source assertions"


def _patch_replace(
    task: dict[str, Any],
    source_file: str,
    context: dict[str, Any],
    upstream: Path,
    install_dir: str,
    contents: dict[str, str],
) -> tuple[str, str]:
    config = task["ansible.builtin.replace"]
    relative = _mapped_source_path(config.get("path"), context, install_dir)
    source = _read_source(upstream, relative, contents)
    replacement = _render_text(config.get("replace", ""), context)
    try:
        patched, count = _apply_runtime_patch(
            task["name"],
            source,
            allow_already_upstream=True,
            rendered_replacement=replacement,
            return_count=True,
        )
    except AssertionError as exc:
        raise TaskCheckError(
            f"replace failed in {source_file}: task {task.get('name')!r}; "
            f"upstream path {relative}; {exc}"
        ) from exc
    contents[relative] = patched
    return relative, "evaluated" if count else "already upstream"


def _blockinfile(
    task: dict[str, Any],
    source_file: str,
    context: dict[str, Any],
    upstream: Path,
    install_dir: str,
    contents: dict[str, str],
) -> tuple[str, str]:
    config = task["ansible.builtin.blockinfile"]
    relative = _mapped_source_path(config.get("path"), context, install_dir)
    source = _read_source(upstream, relative, contents)
    marker = _render_text(config.get("marker", "# {mark} ANSIBLE MANAGED BLOCK"), context)
    begin = marker.replace("{mark}", "BEGIN")
    end = marker.replace("{mark}", "END")
    if begin in source and end in source:
        return relative, "already upstream"
    anchor = config.get("insertbefore") or config.get("insertafter")
    if not isinstance(anchor, str):
        raise TaskCheckError(
            f"blockinfile task has no evaluable insertion anchor in {source_file}: "
            f"{task.get('name')!r}; upstream path {relative}"
        )
    if anchor == "EOF":
        index = len(source)
    else:
        match = re.search(anchor, source, flags=re.MULTILINE)
        if match is None:
            raise TaskCheckError(
                f"blockinfile anchor does not match in {source_file}: task {task.get('name')!r}; "
                f"upstream path {relative}; anchor {anchor!r}"
            )
        index = match.start() if config.get("insertbefore") else match.end()
    block_value = config.get("block", "")
    if isinstance(block_value, str):
        block = _render_text(block_value, context)
    else:
        raise TaskCheckError(f"blockinfile block is not text in {source_file}: {task.get('name')!r}")
    insertion = f"{begin}\n{block.rstrip()}\n{end}\n"
    if index and source[index - 1] != "\n":
        insertion = "\n" + insertion
    contents[relative] = source[:index] + insertion + source[index:]
    return relative, "evaluated"


def _lineinfile(
    task: dict[str, Any],
    source_file: str,
    context: dict[str, Any],
    upstream: Path,
    install_dir: str,
    contents: dict[str, str],
) -> tuple[str, str]:
    config = task["ansible.builtin.lineinfile"]
    relative = _mapped_source_path(config.get("path"), context, install_dir)
    source = _read_source(upstream, relative, contents)
    line = _render_text(config.get("line", ""), context)
    if line in source:
        return relative, "already upstream"
    regexp = config.get("regexp")
    if isinstance(regexp, str):
        source, count = re.subn(regexp, line, source, count=1, flags=re.MULTILINE)
        if count:
            contents[relative] = source
            return relative, "evaluated"
    anchor = config.get("insertbefore") or config.get("insertafter")
    if anchor == "EOF":
        contents[relative] = source + ("" if source.endswith("\n") else "\n") + line + "\n"
        return relative, "evaluated"
    if isinstance(anchor, str):
        match = re.search(anchor, source, flags=re.MULTILINE)
        if match is not None:
            index = match.start() if config.get("insertbefore") else match.end()
            contents[relative] = source[:index] + line + "\n" + source[index:]
            return relative, "evaluated"
    raise TaskCheckError(
        f"lineinfile anchor does not match in {source_file}: task {task.get('name')!r}; "
        f"upstream path {relative}"
    )


def _task_key(task: dict[str, Any], source_file: str, index: int) -> tuple[str, str]:
    return source_file, task.get("name", f"unnamed task {index}")


def _audit_patches(upstream: Path) -> AuditResult:
    defaults: dict[str, Any] = {}
    for defaults_file in sorted((ROLE_ROOT / "defaults/main").glob("*.yml")):
        defaults.update(yaml.safe_load(defaults_file.read_text()) or {})
    install_dir = defaults.get(INSTALL_DIR_NAME)
    if not isinstance(install_dir, str) or not install_dir.strip("/"):
        raise TaskCheckError(f"cannot derive {INSTALL_DIR_NAME} from Hermes role defaults")
    context: dict[str, Any] = dict(defaults)
    context.update(ansible_check_mode=False, _register_paths={})
    contents: dict[str, str] = {}
    register_paths: dict[str, list[str]] = {}
    report = AuditResult()

    for index, (task, source_file) in enumerate(_SOURCED_TASKS):
        key = _task_key(task, source_file, index)
        if key in ALLOWLISTED_TASKS:
            report.outcomes[key] = TaskOutcome("allowlisted", ALLOWLISTED_TASKS[key])
            continue
        module_keys = [name for name in task if name.startswith("ansible.builtin.")]
        if len(module_keys) != 1:
            report.outcomes[key] = TaskOutcome("failed", "expected exactly one Ansible builtin module")
            report.failure = f"{source_file}: task {key[1]!r}: expected exactly one Ansible builtin module"
            break
        module = module_keys[0]
        try:
            if module == "ansible.builtin.slurp":
                paths = _register_slurp(
                    task, source_file, context, upstream, install_dir, contents, register_paths
                )
                detail, status = paths, "evaluated"
            elif module == "ansible.builtin.assert":
                local, source_vars = _render_task_vars(task, context, register_paths)
                detail = _run_assert(task, source_file, local, source_vars, register_paths)
                status = "evaluated"
            elif module == "ansible.builtin.replace":
                local, _ = _render_task_vars(task, context, register_paths)
                detail, status = _patch_replace(
                    task, source_file, local, upstream, install_dir, contents
                )
            elif module == "ansible.builtin.blockinfile":
                local, _ = _render_task_vars(task, context, register_paths)
                detail, status = _blockinfile(
                    task, source_file, local, upstream, install_dir, contents
                )
            elif module == "ansible.builtin.lineinfile":
                local, _ = _render_task_vars(task, context, register_paths)
                detail, status = _lineinfile(
                    task, source_file, local, upstream, install_dir, contents
                )
            else:
                raise TaskCheckError(f"unsupported task module {module}")
        except Exception as exc:  # Preserve task provenance in any evaluator failure.
            message = (
                f"{source_file}: task {key[1]!r}: {exc}"
                if isinstance(exc, TaskCheckError)
                else f"{source_file}: task {key[1]!r}: evaluator error {type(exc).__name__}: {exc}"
            )
            report.outcomes[key] = TaskOutcome("failed", message)
            report.failure = message
            break
        report.outcomes[key] = TaskOutcome(status, detail)
        context["_register_paths"] = register_paths

    return report


def _expected_tag() -> str:
    defaults = yaml.safe_load(VERSION_FILE.read_text()) or {}
    version = defaults.get("hermes_agent_version")
    if version is None:
        pytest.fail(f"{VERSION_FILE.relative_to(REPO_ROOT)} has no hermes_agent_version")
    return "v" + str(version)


@pytest.fixture(scope="module")
def upstream_audit() -> AuditResult:
    expected_tag = _expected_tag()
    source = os.environ.get("HERMES_UPSTREAM_SRC")
    if not source:
        if os.environ.get("CI") == "true":
            pytest.fail(
                f"HERMES_UPSTREAM_SRC is required in CI for pinned Hermes tag {expected_tag}"
            )
        pytest.skip(
            f"HERMES_UPSTREAM_SRC is unset; set it to the checkout tagged {expected_tag}"
        )
    upstream = Path(source)
    try:
        actual_tag = subprocess.check_output(
            ["git", "-C", str(upstream), "describe", "--tags", "--exact-match"],
            text=True,
            stderr=subprocess.PIPE,
            timeout=15,
        ).strip()
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        detail = getattr(exc, "stderr", None) or str(exc)
        actual_tag = f"<unavailable: {str(detail).strip()}>"
    if actual_tag != expected_tag:
        pytest.fail(
            f"Hermes upstream tag mismatch: expected {expected_tag!r}, "
            f"checkout {str(upstream)!r} reports {actual_tag!r}"
        )
    return _audit_patches(upstream)


@pytest.mark.parametrize("source_file,task_name", _TASK_CASES, ids=[f"{file}:{name}" for file, name in _TASK_CASES])
def test_role_patch_task_applies_to_pinned_upstream(
    source_file: str, task_name: str, upstream_audit: AuditResult
) -> None:
    key = (source_file, task_name)
    outcome = upstream_audit.outcomes.get(key)
    if outcome is None:
        if upstream_audit.failure:
            pytest.skip(f"not reached after {upstream_audit.failure}")
        pytest.fail(f"{source_file}: task {task_name!r} was neither evaluated nor allowlisted")
    if outcome.status == "failed":
        pytest.fail(outcome.detail)
    assert outcome.status in {"evaluated", "already upstream", "allowlisted"}, (
        f"{source_file}: task {task_name!r} has unexpected status {outcome.status!r}"
    )


def test_upstream_patch_audit_is_complete(upstream_audit: AuditResult) -> None:
    if upstream_audit.failure:
        pytest.skip(f"summary unavailable after {upstream_audit.failure}")
    expected = set(_TASK_CASES)
    assert set(upstream_audit.outcomes) == expected, (
        "every task imported by pinned_patches.yml must be evaluated or allowlisted"
    )
    assert upstream_audit.evaluated > 0, "the patch audit evaluated no tasks"
    assert upstream_audit.allowlisted == len(ALLOWLISTED_TASKS)
    print(
        "Hermes upstream patch audit: "
        f"evaluated={upstream_audit.evaluated} "
        f"allowlisted={upstream_audit.allowlisted} "
        f"already_upstream={upstream_audit.already_upstream}"
    )
