from __future__ import annotations

from conftest import (
    _combined_assert_task,
    _task,
)


def test_cron_cli_exit_code_condition_covers_the_retired_patch() -> None:
    """The cron exit-code behavior is upstream-native, not a role patch.

    Upstream's ``cmd_cron`` used to call ``cron_command(args)`` and discard
    the return value, so a failed ``hermes cron`` action exited 0. Measured
    on the live guest 2026-08-16: ``hermes cron run <missing>`` printed
    "Failed to run job: ... not found" and still returned 0. It is loud to a
    human and silent to a program, which is why the brain watchdog re-reads
    job state off ``cron list --all`` rather than trusting ``$?``.

    Retired as a role patch (2026-09): upstream's generated ``cmd_cron`` now
    forwards the return value itself via ``_forward_command(...,
    forward_return=True)``. There is no role-patch before/after pair left to
    unit test — the condition below is asserted against the live installed
    source in "Assert upstream still supplies the behavior these retired
    patches used to add"; this test only pins that the condition exists.
    """
    conditions = [
        c
        for c in _task(
            "Assert upstream still supplies the behavior these retired patches used to add"
        )["ansible.builtin.assert"]["that"]
        if "hermes_agent_cli_main_source" in c
    ]
    assert conditions, "no assertion covers the cron CLI exit code"
    assert any("forward_return=True" in c for c in conditions)
