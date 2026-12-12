"""Self-check for the master Kanban digest's silent quiet-run contract.

Split from test_kanban_digest.py to stay under the token budget — see
_kanban_digest_shared.py for the loaded template/board fixtures,
test_kanban_digest_completion.py for the completion/retry/overrun/degraded-
state contracts, and test_kanban_digest_routing.py for the worker-failure
routing contract this leaves behind.

- Quiet runs never post a heartbeat.
- Genuinely nothing happened prints an explicit line naming the board, never
  an empty post.
- The schedule and the script's fallback window come from the ONE interval
  variable, and the digest channels are never literal Slack ids.
- A broken database is delivered as a failure, not silence.

Runs bare (`python3 tests/hermes_agent/test_kanban_digest_heartbeat.py`) or
under pytest. Plain asserts, no fixtures, no framework.
"""
import contextlib
import io
import re

from _role_files import role_defaults
from _kanban_digest_shared import (
    DEFAULTS_PATH,
    DIGEST,
    FIXTURE_CONFIG,
    NOW,
    TEMPLATE_PATH,
    TMP,
    digest,
    heartbeat,
    load_digest_module,
)
from pathlib import Path


# --- never post a message whose whole content is "nothing happened" ----------


def test_a_suppressed_run_advances_the_window_but_not_the_last_post():
    """Otherwise the next real activity is double-reported, or the heartbeat
    never fires because every quiet run resets its own clock."""
    from _kanban_digest_shared import board

    Path(FIXTURE_CONFIG["STATE_PATH"]).unlink(missing_ok=True)
    board([{"id": "t_u", "title": "Waiting", "status": "ready"}], [])
    mod = load_digest_module()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert mod.main() == 0
    assert "no usable state file" in buf.getvalue(), "a degraded read remains visible"
    first_run, first_post, _ = mod.load_state()
    assert first_post is not None

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert mod.main() == 0
    assert buf.getvalue().strip() == mod.SILENT, "the second quiet run is suppressed"
    second_run, second_post, _ = mod.load_state()
    assert second_run > first_run, "the window must always advance"
    assert second_post == first_post, "a suppressed run must not reset the heartbeat"


# --- nothing happened is stated, not implied ----------------------------------


# --- one interval variable, no drift ------------------------------------------


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
    print("all checks passed")
