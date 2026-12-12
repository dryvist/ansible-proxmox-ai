"""Safety contract for the Hermes brain watchdog: debounce, flap coalescing,
and the pause/probe readback.

Split from test_brain_watchdog_contract.py to stay under the token budget —
see _brain_watchdog_shared.py for the loaded template/defaults fixtures and
test_brain_watchdog_saturation.py for the probe-deadline, saturation, and
reconcile contracts this leaves behind.

The template already implements debounce, flap coalescing and a sustained-flap
escalation. Nothing pinned them. `test_queue_recovery_contract.py` does touch
this template, but only to assert the ALERT TEXT is honest (that it reports
command outcomes and disclaims queue health). The logic that decides whether
to pause the fleet at all — the streak debounce and the flap coalescing — had
no coverage. That gap is what this file closes; the alert-honesty assertions
are deliberately left where they already live rather than duplicated here.
"""

from _brain_watchdog_shared import DEFAULTS, WATCHDOG


def test_a_flap_episode_is_not_cleared_while_the_brain_is_still_down() -> None:
    """THE PROPERTY THAT KEEPS ONE OUTAGE TO ONE MESSAGE PAIR.

    flap_summary_check runs every invocation and used to clear the whole
    episode — cooldown window, flap count, sustained-page re-arm — as soon as
    the cooldown timer elapsed, regardless of state. During a wedge whose down
    phase outlasts the cooldown that disarmed every gate mid-outage: the next
    edge was no longer inside a cooldown, so it alerted as a fresh outage, and
    the episode repeated one down + one up message per flap cycle for hours.

    An episode ends when the brain is UP. While it is down the window must be
    extended and nothing cleared, so the `rm -f` must be unreachable until the
    state is up.
    """
    body = WATCHDOG.split("flap_summary_check() {")[1].split("\n}")[0]

    guard = body.index('if [[ "${state}" != "up" ]]; then')
    extend = body.index('> "${FLAP_COOLDOWN_FILE}"', guard)
    early_return = body.index("return 0", extend)
    clear = body.index("rm -f", guard)

    assert extend < early_return < clear, \
        "while down, the cooldown window must be extended and the function must " \
        "return before anything is cleared"
    assert "${SUSTAINED_REARM_FILE}" in body[clear:], \
        "the sustained-page re-arm is episode state and must be cleared only on recovery"


def test_watchdog_is_enabled_by_default() -> None:
    """Regression guard for the 2026-08-01 flip. A silent revert back to false
    would leave the fleet with no auto-pause the next time the brain drops —
    exactly the incident that prompted enabling it."""
    assert "hermes_agent_brain_watchdog_enabled: true" in DEFAULTS


def test_probe_is_a_real_completion_not_a_liveness_endpoint() -> None:
    """THE TRAP THIS WATCHDOG EXISTS TO AVOID.

    A probe against /v1/models or any bare health endpoint can return 200 while
    the engine is wedged and generating nothing — confirmed live 2026-07-16,
    where a broken batch scheduler kept answering HTTP 200 with
    finish_reason=error and zero tokens. The probe must hit chat/completions
    with a real message body and verify BOTH a real finish_reason AND a
    nonzero completion_tokens count, not just a 200 status code.
    """
    assert 'PROBE_URL="${BASE_URL}/chat/completions"' in WATCHDOG
    assert '\\"messages\\":[{\\"role\\":\\"user\\",\\"content\\":\\"ping\\"}]' in WATCHDOG
    assert '"finish_reason"' in WATCHDOG
    assert '"completion_tokens"' in WATCHDOG
    # A bare HTTP-200 check without the body assertions would silently pass a
    # wedged engine — the probe must require both.
    assert '[[ "${code}" == "200" ]] \\' in WATCHDOG


def test_the_raw_probe_result_is_persisted_before_the_busy_grace_escalation() -> None:
    """The Vikunja Kanban bridge (roles/hermes_agent/templates/vikunja-bridge.py.j2)
    gates intake on this file rather than standing up a second probe against the
    same router alias. It must see what THIS probe actually returned, so the
    write has to land before `result` can be overwritten by the sustained-busy
    escalation to "down".
    """
    before_escalation, _, after = WATCHDOG.partition('result="down"\nfi')
    assert 'printf \'%s\\n\' "${result}" > "${STATE_DIR}/probe_state"' in before_escalation, (
        "the probe_state file must be written before the busy-grace escalation "
        "can overwrite `result`"
    )


if __name__ == "__main__":
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            _fn()
            print(f"ok  {_name}")
    print("all checks passed")
