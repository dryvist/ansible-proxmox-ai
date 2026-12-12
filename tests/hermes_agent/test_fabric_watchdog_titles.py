"""ntfy titles for the absence-of-success watchdog are keyed on the job or store.

Each title names the job or store alone; counters stay in the body. A recovery
repeats its job's stale title and carries the white_check_mark tag.

These drive the real main() tick with ntfy captured.
"""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest

from _fabric_watchdog_shared import MINUTE, NOW, WD, job, write_stores

STALE_TITLE = "cron-success-watchdog: job STALE - default/digest"


@pytest.fixture
def tick(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Run one real main() tick and return the ntfy posts it made, in order.

    State lives in a per-test file, so ticks share memory only with each other.
    The clock is pinned to the moment each call names.
    """
    monkeypatch.setattr(WD, "STATE_PATH", str(tmp_path / "cron-success.json"))
    posts: list[dict] = []

    def capture(title, text, priority="default", tags="robot"):
        posts.append({"title": title, "text": text, "priority": priority, "tags": tags})

    monkeypatch.setattr(WD, "ntfy", capture)

    def run_tick(jobs, *, now=NOW, profiles=None, paused=None) -> list[dict]:
        write_stores(jobs, profiles=profiles, paused=paused)
        monkeypatch.setattr(WD, "time", SimpleNamespace(time=lambda: now))
        posts.clear()
        assert WD.main() == 0
        return list(posts)

    return run_tick


def _without_slot_waits(posts: list[dict]) -> list[dict]:
    """Drops slot-wait posts, which a stalled job's already-past slot also produces."""
    return [p for p in posts if p["tags"] != "hourglass_flowing_sand"]


def _baseline_then_stall(tick, cadence_min: int = 15) -> list[dict]:
    """Baseline, then one stall: the job last succeeded at NOW - 5m."""
    fleet = [job("digest", cadence_min=cadence_min, last_ok_ago_min=5)]
    assert tick(fleet) == []
    return _without_slot_waits(tick(fleet, now=NOW + 175 * MINUTE))


def test_a_flapping_job_posts_its_mute_under_its_own_stale_title(tick) -> None:
    """A flapping job's mute line posts under the job's stale title."""
    tick([job("digest", cadence_min=15, last_ok_ago_min=1)])
    posts: list[dict] = []
    t = NOW
    for _ in range(3):
        t += 100 * MINUTE
        posts += _without_slot_waits(
            tick([job("digest", cadence_min=15, last_ok_ago_min=1)], now=t)
        )
        t += 5 * MINUTE
        ran_a_minute_ago = -((t - NOW) / MINUTE) + 1
        posts += _without_slot_waits(
            tick([job("digest", cadence_min=15, last_ok_ago_min=ran_a_minute_ago)], now=t)
        )
    assert {p["title"] for p in posts} == {STALE_TITLE}, posts
    assert [p for p in posts if "FLAPPING" in p["text"]], "the mute itself must post"
