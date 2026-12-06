"""Router contracts a changed path can reach, for paths no narrower selector rule covers."""

from __future__ import annotations

import functools
import re
from pathlib import Path

import router_shards
from router_shards import _contract_sources, load_router_contracts

# Every router contract job installs these, so a change to one can affect any contract.
ROUTER_INPUTS = ("ansible.cfg", "requirements.yml", ".github/actions/router-deps/",
                 ".github/actions/galaxy-git-refs/")
_ROLE_REFERENCE = re.compile(r"(?:\broles/|\.\./|\b(?:name|role):\s*['\"]?)([A-Za-z0-9_]+)")
_COMMENT_LINE = re.compile(r"^\s*#.*$", re.MULTILINE)


@functools.cache
def _code(relative: str) -> str:
    """File text without whole-line comments, which name files without reading them."""
    try:
        text = (router_shards.REPO_ROOT / relative).read_text(encoding="utf-8", errors="ignore")
        return _COMMENT_LINE.sub("", text)
    except OSError:
        return ""


@functools.cache
def _role_files(role: str) -> frozenset[str]:
    """Files Ansible can load from a role; its README and docs/ are prose."""
    root = router_shards.REPO_ROOT / "roles" / role
    return frozenset(path.relative_to(router_shards.REPO_ROOT).as_posix() for path in root.rglob("*")
                     if path.is_file() and len(path.relative_to(root).parts) > 1
                     and path.relative_to(root).parts[0] != "docs")


@functools.cache
def _support_files() -> tuple[tuple[str, str], ...]:
    """Non-contract files under tests/llm_router that contracts load by name."""
    contracts = {playbook for entry in load_router_contracts() for playbook in entry}
    return tuple((path.name, path.relative_to(router_shards.REPO_ROOT).as_posix())
                 for path in sorted((router_shards.REPO_ROOT / "tests/llm_router").rglob("*"))
                 if path.is_file() and path.suffix != ".py"
                 and path.relative_to(router_shards.REPO_ROOT).as_posix() not in contracts)


@functools.cache
def _references(relative: str) -> tuple[frozenset[str], frozenset[str]]:
    """Support files and role files one file names, and the roles it names."""
    content = _code(relative)
    roles = frozenset(role for role in _ROLE_REFERENCE.findall(content) if (router_shards.REPO_ROOT / "roles" / role).is_dir())
    files = {support for name, support in _support_files() if name in content}
    for role in roles:
        files |= _role_files(role)
    return frozenset(files), roles


def _path_mentions(path: str) -> list[re.Pattern[str]]:
    """Ways a contract can name a file: from the repo root, from tests/, or by a parent directory."""
    parts = Path(path).parts
    names = {"/".join(parts[:end]) for end in range(2, len(parts))}
    if parts[0] == "tests":
        names |= {"/".join(parts[1:end]) for end in range(3, len(parts))}
    patterns = [re.compile(rf"(?<![\w.-]){re.escape(name)}(?![\w.-]|/[\w.-])") for name in names]
    files = {path} | ({"/".join(parts[1:])} if parts[0] == "tests" and len(parts) > 2 else set())
    patterns += [re.compile(rf"(?<![\w.-]){re.escape(name)}(?![\w.-])") for name in files]
    return patterns


def _contract_reach(entry: list[str]) -> tuple[set[str], set[str]] | None:
    """Files a contract entry can read and the roles it names, or None when an import is dynamic."""
    files: set[str] = set()
    for playbook in entry:
        sources, unresolved = _contract_sources(playbook, set(), strict=True)
        if unresolved:
            return None
        files.update(relative for relative, _ in sources)
    roles: set[str] = set()
    pending = list(files)
    while pending:
        reached, named = _references(pending.pop())
        roles |= named
        pending.extend(reached - files)
        files |= reached
    return files, roles


def router_path_entries(paths: list[str], matrix: list[list[str]]) -> list[list[str]]:
    """Router contracts that can read one of paths, for paths no narrower rule covers.

    A contract reads the files it imports, the test support files it names, and
    every file of a role it names. A path none of those mention cannot change
    its result. Develop and main still run every contract after merge.
    """
    if any(path in ROUTER_INPUTS or path.startswith(ROUTER_INPUTS) for path in paths):
        return matrix
    mentions = [pattern for path in paths for pattern in _path_mentions(path)]
    changed_roles = {path.split("/")[1] for path in paths if path.startswith("roles/") and path.count("/") > 1}
    hits: dict[str, bool] = {}

    def hit(relative: str) -> bool:
        if relative not in hits:
            hits[relative] = relative in paths or any(pattern.search(_code(relative)) for pattern in mentions)
        return hits[relative]

    selected = []
    for entry in matrix:
        reach = _contract_reach(entry)
        if reach is None or changed_roles & reach[1] or any(hit(relative) for relative in reach[0]):
            selected.append(entry)
    return selected
