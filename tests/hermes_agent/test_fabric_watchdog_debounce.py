"""fabric_watchdog debounce, executed.

fabric-watchdog.sh is rendered with the role defaults and one test target, then
run once per probe tick in a temporary state dir. A stub curl answers each probe
from a queue the test fills and records every ntfy publish, so each assertion is
about what the script sends on which tick. Thresholds come from
defaults/main.yml and are not re-typed here.

Lives under tests/hermes_agent/ because fabric_watchdog runs on the Hermes guest.
"""

from __future__ import annotations

import re
import urllib.request
from pathlib import Path

import pytest
from _fabric_watchdog_shared import WD as success_watchdog
from _role_files import template_text
from _shell_harness_shared import (
    ROLES,
    defaults_of,
    headers_of,
    install_stubs,
    queue_probe_codes,
    records,
    render,
    run_script,
)

ROLE = ROLES / "fabric_watchdog"
DEFAULTS = defaults_of("fabric_watchdog")
DOWN_AFTER = DEFAULTS["fabric_watchdog_down_after"]
UP_AFTER = DEFAULTS["fabric_watchdog_up_after"]
NTFY_URL = "https://ntfy.test.invalid/ai"
TARGET_URL = "https://probe.test.invalid/health"
DOWN_TITLE = "fabric watchdog: probe DOWN"
RECOVERED_TITLE = "fabric watchdog: probe recovered"


class Watchdog:
    """One rendered fabric-watchdog.sh, its stubs, and its temporary state dir."""

    def __init__(self, root: Path) -> None:
        self.env = install_stubs(root)
        self.state_dir = root / "state"
        self.script = root / "fabric-watchdog.sh"
        context = {
            **DEFAULTS,
            "ansible_managed": "test render",
            # The template harness reads YAML defaults as data; model the
            # resolved builtin-provider value used by this probe fixture.
            "fabric_watchdog_hindsight_enabled": False,
            "fabric_watchdog_state_dir": str(self.state_dir),
            "fabric_watchdog_ntfy_url": NTFY_URL,
            "fabric_watchdog_targets": [{"name": "probe", "url": TARGET_URL, "ok_codes": "200"}],
        }
        self.script.write_text(render(template_text(ROLE, "fabric-watchdog.sh.j2"), context))
        self.script.chmod(0o755)

    def drive(self, codes: list[str]) -> list[int]:
        """Run one tick per probe status; return how many publishes each tick sent."""
        sent_per_tick = []
        for code in codes:
            queue_probe_codes(self.env, [code])
            before = len(self.posts())
            proc = run_script(self.script, [], self.env)
            assert proc.returncode == 0, proc.stderr
            sent_per_tick.append(len(self.posts()) - before)
        return sent_per_tick

    def posts(self) -> list[dict]:
        return records(self.env, "posts.jsonl")

    def committed(self) -> str | None:
        """The edge the script has committed, or None before any edge."""
        path = self.state_dir / "probe.state"
        return path.read_text().strip() if path.exists() else None


@pytest.fixture
def watchdog(tmp_path: Path) -> Watchdog:
    return Watchdog(tmp_path)


def test_the_success_watchdog_publishes_only_to_the_ntfy_hub(monkeypatch: pytest.MonkeyPatch) -> None:
    """The absence-of-success half of this role publishes through the same hub."""
    requested: list[str] = []

    class _Response:
        def __enter__(self) -> _Response:
            return self

        def __exit__(self, *exc: object) -> bool:
            return False

        def read(self) -> bytes:
            return b""

    def fake_urlopen(request: urllib.request.Request, timeout: float) -> _Response:
        requested.append(request.full_url)
        return _Response()

    monkeypatch.setattr(success_watchdog, "NTFY_URL", NTFY_URL)
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    success_watchdog.ntfy("cron success watchdog: test", "probe")
    assert requested == [NTFY_URL]
