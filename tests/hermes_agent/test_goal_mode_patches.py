from __future__ import annotations

import re
from typing import Any

import pytest

from conftest import (
    ACTIVE_STATUSES,
    JUDGE_ERROR,
    ROLE_ROOT,
    _apply_runtime_patch,
    _goal_fields,
    _replace_task,
    _patched_create_task,
    _patched_goal_loop,
    _task,
    _task_db,
    PATCHED_JUDGE_CALL_SOURCE,
    PATCHED_JUDGE_AVAILABLE_SOURCE,
    PATCHED_KANBAN_GOAL_LOOP_SOURCE,
    role_tasks,
    role_tasks_text,
)

RETIRED_UPSTREAM_ADOPTED_PATCH_NAMES = (
    "Patch Hermes goal completion gate for the four-value judge result",
    "Patch Hermes protocol-violation message to name the model-did-not-call case",
    "Patch Hermes protocol-violation crashes to retry within the card budget",
)


def test_goal_judge_availability_probe_logs_both_declines() -> None:
    # Fail-open is preserved — an unreachable judge must not wedge goal-mode
    # workers — but neither decline may be silent: a skipped completion gate
    # means the card completed with nothing judging it.
    namespace: dict[str, Any] = {}
    exec(PATCHED_JUDGE_AVAILABLE_SOURCE, namespace)  # noqa: S102
    warnings: list[tuple] = []
    namespace["logger"] = type(
        "L", (), {"warning": lambda self, *a, **k: warnings.append(a)}
    )()

    namespace["get_text_auxiliary_client"] = lambda task: (_ for _ in ()).throw(
        RuntimeError("no config")
    )
    namespace["__builtins__"] = __builtins__
    assert namespace["_goal_judge_available"]() is False
    assert len(warnings) == 1

    # A lookup that succeeds but yields nothing usable is the second silent
    # path, and it is the one a missing API key produces.
    import sys as _sys
    import types as _types

    stub = _types.ModuleType("agent.auxiliary_client")
    stub.get_text_auxiliary_client = lambda task: (None, "")
    _sys.modules["agent.auxiliary_client"] = stub
    try:
        assert namespace["_goal_judge_available"]() is False
    finally:
        del _sys.modules["agent.auxiliary_client"]
    assert len(warnings) == 2
    assert all("goal judge unavailable" in str(call[0]) for call in warnings)


# The six conversation_loop.py patches that forced a flat unjittered retry
# wait, disabled adaptive rate-limit backoff and transport recovery, and
# permanently forced debug logging on. All six reapplied on every converge
# once merged; removing them from the task list is the actual fix, so the
# regression this guards is a silent re-add of any one of them.
REVERTED_CLIENT_BACKOFF_PATCH_NAMES = (
    "Patch Hermes exception retry delay for the local serial backend",
    "Patch Hermes invalid-response retry delay for the local serial backend",
    "Disable adaptive rate-limit backoff for the local serial backend",
    "Disable the extra transport-recovery attempt cycle",
    "Enable prompt-safe Hermes request size metrics at DEBUG",
    "Enable prompt-safe Hermes token usage metrics at DEBUG",
)
# v0.22.5 routes the length-continuation caller through boosted_output_cap(),
# so only the retry-boost ceiling patch is still needed.
KEPT_MAX_TOKENS_CEILING_PATCH_NAMES = (
    "Patch hermes-agent retry boost to respect the configured max_tokens ceiling",
)


# The worker-spawn "--quiet" patch this used to exercise is retired
# (2026-09): v0.22.5 runs the goal loop on the profile owner, so there is no
# role-patch before/after diff left to unit test here. Coverage moved to
# "Assert upstream still supplies the behavior these retired patches used to
# add" (patches_verify.yml), asserted against the live installed source at
# converge time.


GOAL_JUDGE_LATENCY_PATCH_NAMES = (
    "Patch Hermes goal judge to time its model call",
    "Patch Hermes goal judge to emit its model call latency",
)
