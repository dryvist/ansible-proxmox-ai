from __future__ import annotations

import ast
import re

import yaml

from test_locked_profile_contract import ROLE_ROOT, _locked


def test_locked_profile_keys_are_allowed_by_runtime_assertion() -> None:
    tasks = yaml.safe_load((ROLE_ROOT / "tasks/assert-locked-profile.yml").read_text())
    assertion = next(
        task["ansible.builtin.assert"]
        for task in tasks
        if "ansible.builtin.assert" in task
        and any(
            "difference(" in expression
            for expression in task["ansible.builtin.assert"]["that"]
        )
    )
    expression = next(
        expression
        for expression in assertion["that"]
        if "difference(" in expression
    )
    match = re.search(r"difference\(\s*(\[[^\]]*\])\s*\)", expression, re.DOTALL)
    assert match, "locked-profile assertion must contain a parseable difference([...]) allowlist"
    allowed_keys = set(ast.literal_eval(match.group(1)))

    rejected_keys = {
        profile["name"]: sorted(set(profile) - allowed_keys)
        for profile in _locked()
        if set(profile) - allowed_keys
    }
    assert not rejected_keys, (
        "locked profiles use keys rejected by assert-locked-profile.yml: "
        f"{rejected_keys}"
    )
