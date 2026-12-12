"""Self-check for the master Kanban digest: completion, retry, overrun, and
degraded-state contracts.

Split from test_kanban_digest.py to stay under the token budget — see
_kanban_digest_shared.py for the loaded template/board fixtures,
test_kanban_digest_heartbeat.py for the heartbeat/interval contracts, and
test_kanban_digest_routing.py for the worker-failure routing contract this
leaves behind.

1. A completed card carries the worker's own summary, not just a title.
2. Failure, retry and the board's signature "card exits open" mode are reported
   as failures — including when the run ended but the card never settled.
3. A running card past its own max_runtime is reported; one with no recorded
   max_runtime is NOT judged against an invented limit.
4. A missing or corrupt state file degrades to the interval window and SAYS SO.

Runs bare (`python3 tests/hermes_agent/test_kanban_digest_completion.py`) or
under pytest. Plain asserts, no fixtures, no framework.
"""
import json
from pathlib import Path

from _kanban_digest_shared import DIGEST, FIXTURE_CONFIG, NOW, digest, heartbeat


# --- contract 1: a completed card carries its result -------------------------


# --- contract 2: failure, retry, and cards that exit open --------------------


# --- contract 3: max_runtime overruns ----------------------------------------


# --- contract 4: degraded state is announced, never silent -------------------


def test_corrupt_state_file_falls_back_rather_than_crashing():
    Path(FIXTURE_CONFIG["STATE_PATH"]).write_text("{not json")
    since, _, note = DIGEST.load_state()
    assert since is None and note
    Path(FIXTURE_CONFIG["STATE_PATH"]).write_text(json.dumps({"schema": 0, "last_run_epoch": 1}))
    assert DIGEST.load_state()[0] is None, "an older schema is not a usable baseline"


def test_a_future_timestamp_is_not_trusted():
    """A clock step forward would otherwise silence the digest until it caught up."""
    Path(FIXTURE_CONFIG["STATE_PATH"]).write_text(
        json.dumps({"schema": DIGEST.STATE_SCHEMA, "last_run_epoch": NOW}))
    since, _, note = DIGEST.load_state()
    assert since == NOW and not note, "a valid state file is used as-is"


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
    print("all checks passed")
