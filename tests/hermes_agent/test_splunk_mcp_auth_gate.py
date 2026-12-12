"""A delivered-but-dead Splunk MCP credential fails the converge, not the fleet.

The splunk cards' `enabled` gate deliberately excludes the token (defaults:
"queries simply fail to authenticate until then"), which is the right inert
posture for an UNSEEDED token — but it also meant a SEEDED, expired token
401'd every hourly triage run for a week with nothing in the repo or the
converge hinting at it (WS1, 2026-07-31). This pins the converge-time gate
that closes the gap: a hidden probe POSTs an MCP initialize against the
gateway route with the delivered token (accepting 401/403 as well as 200 so
an auth failure surfaces as a real status rather than an opaque no_log module
failure), and a separate visible assert fails the converge on anything but
200 — ordered before the enqueuer reconcile so a converge cannot (re-)enable
cards against a credential it just proved dead.

Runs bare (`python3 tests/hermes_agent/test_splunk_mcp_auth_gate.py`) or under
pytest.
"""

from _collection_paths import hermes_role_root

from pathlib import Path
from _role_files import role_tasks_text

REPO_ROOT = Path(__file__).resolve().parents[2]
MAIN_TASKS = role_tasks_text(hermes_role_root("hermes_agent"))

PROBE = "Probe the Splunk MCP token against the gateway route"
GATE = "Assert the Splunk MCP token authenticates against the gateway route"


def test_the_gate_exists_and_runs_before_cards_are_reconciled() -> None:
    """Native-cron reframe: the Splunk-dependent jobs (splunk-triage,
    splunk-security, splunk-parsing, splunk-deepdive, anomaly-hunt) are now
    plain hermes_agent_direct_cron_jobs entries, so the task the gate must
    precede is "Reconcile the agentic direct-deliver digest crons", not the
    retired per-workload Kanban enqueuer reconcile."""
    probe = MAIN_TASKS.find(PROBE)
    gate = MAIN_TASKS.find(GATE)
    reconcile = MAIN_TASKS.find("Reconcile the agentic direct-deliver digest crons")
    assert probe != -1, "the Splunk MCP auth probe task is missing"
    assert gate != -1, "the Splunk MCP auth assertion task is missing"
    assert reconcile != -1
    assert probe < gate < reconcile, "probe, then assert, then job reconcile"


def test_the_probe_is_read_only_and_does_not_abort_on_a_bad_status() -> None:
    """A stale/expired token must reach the visible assert as a real status
    code, not an opaque no_log module failure — that opacity is what let a
    401ing token run silently for a week (WS1, 2026-07-31)."""
    block = MAIN_TASKS[MAIN_TASKS.find(PROBE):MAIN_TASKS.find(PROBE) + 1200]
    assert "changed_when: false" in block, "the probe must not report changed"
    assert "401" in block and "403" in block, (
        "the probe must accept auth-failure statuses instead of failing opaquely")


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
