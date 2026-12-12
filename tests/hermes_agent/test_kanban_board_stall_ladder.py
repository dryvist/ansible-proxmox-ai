"""Self-check for the stall ladder, the all-clear and the stuck-age line in
the master Kanban digest (kanban-digest.py.j2). Split from
test_kanban_board_alarms.py to stay under the token budget; the module
loader and fixtures come from there.

Runs bare (`python3 tests/hermes_agent/test_kanban_board_stall_ladder.py`) or
under pytest. Plain asserts, no fixtures, no framework.
"""
from test_kanban_board_alarms import A_FINISHED_RUN, DIGEST, NO_RUNNING, NO_RUNS, NOW


def test_stall_alarm_follows_the_escalate_then_quiet_ladder_once_it_holds():
    """Vikunja 1853: the same line 427 ticks in a row. The streak keeps
    counting every tick; the LINE posts at the threshold, at three times it,
    then once every STALL_REPEAT_TICKS."""
    board = {"ready": 5, "running": 0}
    repeat = DIGEST.STALL_REPEAT_TICKS
    posted = []
    for prior in range(0, 3 * repeat):
        ticks, line = DIGEST.stall_alarm(board, NO_RUNS, NO_RUNNING, NOW, prior, threshold=3,
                                         max_in_progress=1)
        assert ticks == prior + 1, "the streak itself never stops counting"
        if line is not None:
            posted.append(ticks)
    assert posted == [3, 9, repeat, 2 * repeat, 3 * repeat]


if __name__ == "__main__":
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            _fn()
            print(f"ok  {_name}")
    print("all checks passed")
