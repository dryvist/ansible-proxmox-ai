"""Deployed prompts keep a cache-friendly shape: static text first, per-run text last.

Local engines reuse a cached prompt prefix only while its opening is byte-identical
across runs. A per-run value (a date, a host, a run id) inside a predefined prompt
breaks that for every call. This test fails on any new one; known ones sit in
tests/cache_prefix_allowlist.yaml, and an allowlisted entry that is now clean
also fails, so the list only shrinks.
"""

from __future__ import annotations

import re
import sys
import types
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ALLOWLIST = ROOT / "tests" / "cache_prefix_allowlist.yaml"
PER_RUN = re.compile(
    r"ansible_date_time|now\(|lookup\(\s*['\"]pipe|inventory_hostname|ansible_hostname"
    r"|\b(run|job|request|trace)_id\b"
)
PROMPT_KEY = re.compile(r"(^|_)prompt$")


def _prompt_strings(node, path):
    if isinstance(node, dict):
        for key, value in node.items():
            sub = f"{path}.{key}"
            if isinstance(value, str) and PROMPT_KEY.search(str(key)):
                yield sub, value
            else:
                yield from _prompt_strings(value, sub)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _prompt_strings(value, f"{path}[{index}]")


def _violations() -> set[str]:
    found = set()
    for file in sorted(ROOT.glob("roles/*/defaults/**/*.yml")) + sorted(ROOT.glob("roles/*/vars/**/*.yml")):
        data = yaml.safe_load(file.read_text())
        rel = str(file.relative_to(ROOT))
        for where, text in _prompt_strings(data, rel):
            if PER_RUN.search(text):
                found.add(where)
    return found


def test_no_new_per_run_value_in_a_predefined_prompt() -> None:
    allowed = set(yaml.safe_load(ALLOWLIST.read_text()) or {})
    found = _violations()
    assert not (found - allowed), f"per-run value in a prompt: {sorted(found - allowed)}"
    assert not (allowed - found), f"allowlisted entry is clean now, remove it: {sorted(allowed - found)}"


def test_the_untrusted_classifier_prompt_is_static() -> None:
    source = (ROOT / "roles/llm_router/files/callbacks/untrusted_classify.py").read_text()
    prompt = source.split("_PROMPT = (", 1)[1].split("\n)", 1)[0]
    assert "{" not in prompt and not PER_RUN.search(prompt)


def _merge():
    stub = types.ModuleType("litellm.integrations.custom_logger")
    stub.CustomLogger = type("CustomLogger", (), {})
    sys.modules.setdefault("litellm", types.ModuleType("litellm"))
    sys.modules.setdefault("litellm.integrations", types.ModuleType("litellm.integrations"))
    sys.modules["litellm.integrations.custom_logger"] = stub
    namespace: dict = {}
    source = ROOT / "roles/llm_router/files/callbacks/system_merge.py"
    exec(compile(source.read_text(), str(source), "exec"), namespace)
    return namespace["merge_system_messages"]


def test_merging_keeps_the_first_system_message_first_and_is_deterministic() -> None:
    merge = _merge()
    messages = [
        {"role": "system", "content": "STATIC OPENING"},
        {"role": "user", "content": "question"},
        {"role": "system", "content": "per-run memory"},
    ]
    first = merge(messages)
    assert first[0]["role"] == "system"
    assert first[0]["content"].startswith("STATIC OPENING")
    assert first[0]["content"].endswith("per-run memory")
    assert merge(messages) == first
