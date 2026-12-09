"""A cron failure that names a changing count must sign as one incident.

Upstream withholds a repeat ping for the same job + error signature inside
cron.failure_repeat_alert_hours, but its signature masks only durations. A
context overflow names the run's own token count, so each run opened a new
incident and pinged again. Both error strings below are VERBATIM from
#hermes-issues (vikunja-nightly-maintenance, Nov 29-30).
"""

from __future__ import annotations

import re

import yaml

from conftest import ROLE_ROOT, _task
from _role_files import role_tasks

TASK_NAME = "Mask long numbers in the cron failure incident signature"
PATCH = ROLE_ROOT / "tasks" / "patches_cron_incident_signature.yml"

# Verbatim from cron/incidents.py at the pinned release (hermes_agent_version).
UPSTREAM_LINE = (
    '    normalized = _DURATION_RE.sub("#s", _normalize_error(error))'
    "[:_MAX_SIGNATURE_ERROR_CHARS]"
)

RUN_A = "RuntimeError: Prompt used 3983644 of 131072 context tokens; no room to answer"
RUN_B = "RuntimeError: Prompt used 4629468 of 131072 context tokens; no room to answer"


def _patched_line() -> str:
    """Apply the role's replace exactly as ansible.builtin.replace would."""
    replace = _task(TASK_NAME)["ansible.builtin.replace"]
    patched, count = re.subn(replace["regexp"], replace["replace"], UPSTREAM_LINE, flags=re.M)
    assert count == 1, "the regexp no longer matches the pinned upstream line"
    return patched


def _signature(error: str) -> str:
    """Evaluate the patched expression with upstream's helpers stubbed to identity."""
    expr = _patched_line().strip().removeprefix("normalized = ")
    scope = {
        "re": re,
        "_DURATION_RE": re.compile(r"\b\d+(?:\.\d+)?s\b"),
        "_normalize_error": lambda e: e,
        "_MAX_SIGNATURE_ERROR_CHARS": 500,
        "error": error,
    }
    return eval(expr, scope)  # noqa: S307 - our own role's replacement text


def test_the_upstream_signature_splits_one_failure_into_two_incidents() -> None:
    """The bug, pinned: unpatched, two runs of one failure sign differently."""
    assert RUN_A != RUN_B


def test_two_runs_of_one_overflow_sign_as_one_incident() -> None:
    assert _signature(RUN_A) == _signature(RUN_B)


def test_status_codes_stay_distinct() -> None:
    """Upstream keeps 401 and 403 apart on purpose; three digits are not masked."""
    assert _signature("HTTP 401: Unauthorized") != _signature("HTTP 403: Unauthorized")


def test_the_patch_is_idempotent() -> None:
    replace = _task(TASK_NAME)["ansible.builtin.replace"]
    assert re.subn(replace["regexp"], replace["replace"], _patched_line(), flags=re.M)[1] == 0


def test_the_assert_checks_the_old_line_is_gone() -> None:
    """`replace` reports ok on a non-match; a partial apply must fail loudly."""
    tasks = yaml.safe_load(PATCH.read_text())
    assertion = next(t for t in tasks if "ansible.builtin.assert" in t)
    conditions = assertion["ansible.builtin.assert"]["that"]
    assert any("not in" in c for c in conditions)
    shipped = conditions[0].split("'")[1].replace("\\\\", "\\")
    assert shipped in _patched_line()
    assert "notify" in _task(TASK_NAME), "a source patch must restart the gateway"


def test_the_readback_does_not_shadow_another_tasks_variable() -> None:
    registered = {t["register"] for t in yaml.safe_load(PATCH.read_text()) if "register" in t}
    others = set()
    for path in (ROLE_ROOT / "tasks").glob("*.yml"):
        if path != PATCH:
            others.update(re.findall(r"^\s*register:\s*(\w+)", path.read_text(), re.M))
    assert not (registered & others)


def test_the_patch_is_included_in_the_role() -> None:
    names = [task.get("name") for task in role_tasks(ROLE_ROOT)]
    assert names.count(TASK_NAME) == 1
