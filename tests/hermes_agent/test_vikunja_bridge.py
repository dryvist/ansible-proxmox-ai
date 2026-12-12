"""Contract checks for the Vikunja <-> Hermes Kanban bridge.

The bridge writes to the operator's real board, so the properties worth pinning
are the ones whose violation is expensive and INVISIBLE:

1. It never reports a result it does not have. A running card, an unknown card,
   and a card that is `done` with no completed run must all read as "not
   settled" rather than as success — a false "completed" comment on the
   operator's board is worse than no comment.
2. It never picks up a task it was not given. Every gate in `actionable` is a
   reason NOT to touch a task.
3. Its writes go through the endpoints that actually work. A bucket move is a
   dedicated route; sending `bucket_id` in a task update is a silent no-op that
   would leave the board frozen while every comment still landed correctly —
   the hardest possible failure to notice.
4. The token never reaches the world-readable script.

Runs bare (`python3 tests/hermes_agent/test_vikunja_bridge.py`) or under pytest.
Plain asserts, no fixtures — same shape as the rest of this suite.

The needs_triage/busy lane sweeps (triage_aged_blocked, requeue_busy, the
reconcile busy-routing path, and the intake probe gate) live in
test_vikunja_bridge_lanes.py — split out to stay under the token budget; both
files share fixtures via _vikunja_bridge_shared.py.
"""
import re
from pathlib import Path

from _role_files import role_defaults, role_tasks_text
from _vikunja_bridge_shared import (
    BRIDGE,
    DEFAULTS_PATH,
    ENV_TEMPLATE,
    ROLE,
    SERVICE,
    TASKS,
    TEMPLATE,
    board_db,
)


def test_done_without_a_completed_run_is_not_success():
    """The status column and the run outcome must BOTH agree before this posts
    a success. Either one alone has been wrong on this board before."""
    conn = board_db()
    conn.execute("INSERT INTO tasks VALUES ('c1', 'done', 0, 2)")
    settled, ok, _ = BRIDGE.card_state(conn, "c1")
    assert (settled, ok) == (True, False), "done with no run row must not read as success"

    conn.execute("INSERT INTO tasks VALUES ('c2', 'done', 0, 2)")
    conn.execute("INSERT INTO task_runs VALUES (1, 'c2', 'error', NULL, 'boom', 5)")
    settled, ok, text = BRIDGE.card_state(conn, "c2")
    assert (settled, ok) == (True, False) and "boom" in text


def test_a_failure_comment_carries_the_evidence_not_just_a_verdict():
    conn = board_db()
    conn.execute("INSERT INTO tasks VALUES ('c1', 'failed', 2, 2)")
    conn.execute("INSERT INTO task_runs VALUES (1, 'c1', 'error', NULL, 'stack trace', 9)")
    _, ok, text = BRIDGE.card_state(conn, "c1")
    assert not ok
    for expected in ("status=failed", "outcome=error", "attempts=2/2", "stack trace"):
        assert expected in text, f"{expected!r} missing from {text!r}"


def test_bucket_moves_use_the_dedicated_route_with_post():
    """Two live-verified facts (2026-07-26), each a silent failure if broken.

    ROUTE: Vikunja does not move a task between buckets on a task update — it
    only auto-moves on a `done` flip. Sending bucket_id in an update succeeds
    and moves nothing, freezing the board while every comment still lands.

    METHOD: PUT on this route returns 405 on the running instance, despite
    upstream's client docs saying PUT. POST is what actually works.
    """
    assert "/views/{view}/buckets/{bucket}/tasks" in TEMPLATE, (
        "the bucket move must go through the dedicated bucket-tasks route")
    move = TEMPLATE.split("def move_to_bucket")[1].split("\ndef ")[0]
    # Code only — the docstring names the wrong calls in order to warn against
    # them, and must not be read as the function making them.
    code = move.split('"""')[-1]
    assert '"POST"' in code and '"task_id": task_id' in code, code
    assert '"PUT"' not in code, "PUT returns 405 on the deployed API — POST is the verb"
    assert "bucket_id" not in code, (
        "bucket_id in a task update is the silent-no-op version of this call")


def test_tasks_are_read_from_the_view_tasks_route_not_the_buckets_route():
    """Live-verified 2026-07-26: `/views/{v}/buckets` returns buckets carrying
    only a `count` — no `tasks` key at all — while `/views/{v}/tasks` returns
    the buckets WITH their tasks.

    Reading tasks from `/buckets` therefore yields an empty list for every
    bucket, forever, with a 200 and nothing in any log. The daemon would run
    flawlessly and never pick up a single task — the easiest way to silently
    break the whole bridge, so it is pinned.
    """
    fetch = TEMPLATE.split("def view_buckets")[1].split("\ndef ")[0]
    code = fetch.split('"""')[-1]
    assert "/views/{view}/tasks" in code, code
    called = code.split("api(")[1].split(")")[0]
    assert "buckets" not in called, (
        "the /buckets route carries no tasks — reading it makes intake a silent no-op")

    # ready_tasks must consume that already-fetched list, not re-query.
    ready = TEMPLATE.split("def ready_tasks")[1].split("\ndef ")[0]
    assert "api(" not in ready, "ready_tasks must not issue its own request"
    assert 'board["buckets"]' in ready and 'entry.get("tasks")' in ready, ready


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    for test in tests:
        test()
        print(f"ok  {test.__name__}")
    print(f"\n{len(tests)} checks passed")
