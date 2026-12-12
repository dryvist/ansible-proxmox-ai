"""Drain mechanics: what is in flight, how long to wait, when to restart.

The gateway ticks the default cron store in-process, so `state: restarted`
terminated whatever cron jobs were mid-run. Restarting on a quiet moment is not
a usable mitigation — the fleet spans several profile-scoped stores on a
5-minute tick and a single run may occupy most of an hour — so the drain has to
be mechanical: pause every store, wait for in-flight runs, restart, un-pause.

Ownership of the pauses is the other half and lives in
test_cron_drain_sentinel_ownership.py; the shared harness is _drain_shared.py.
"""

from __future__ import annotations

import subprocess

import pytest
import yaml

from _drain_shared import (  # noqa: F401 - fleet/systemctl are fixtures
    CLAIM_TTL,
    ROLE,
    Systemctl,
    fleet,
    load,
    store,
    systemctl,
)


def test_a_future_dated_claim_does_not_hold_the_restart(tmp_path, fleet) -> None:
    """Clock skew must not make a claim fresh forever (upstream #60703)."""
    store(fleet / "profiles" / "homelab-admin", claim_age_seconds=-3600)
    module = load(tmp_path, fleet, drain_timeout=0)

    assert module.wait_for_drain(module.store_homes(fleet)) == []


def test_the_drain_decisions_reach_the_converge_output() -> None:
    """`command` captures stdout, so without this the decisions are discarded.

    The wrapper logs a pause decision per store, its wait, and its release
    count — and at default verbosity a converge showed only "changed". A guard
    nobody can see deciding is the failure this whole change exists to prevent.
    """
    handlers = yaml.safe_load((ROLE / "handlers" / "main.yml").read_text())
    gateway = next(h for h in handlers if h["name"] == "Restart hermes-gateway")

    echo = next(
        h for h in handlers
        if h.get("listen") == "Restart hermes-gateway"
        and "ansible.builtin.debug" in h
    )
    assert gateway["register"] in echo["ansible.builtin.debug"]["var"]


def test_a_hangup_reaches_the_same_release_as_a_terminate(tmp_path, fleet, systemctl,
                                                         monkeypatch) -> None:
    """A dropped SSH session with a pty sends SIGHUP; it must lift the pause too."""
    module = load(tmp_path, fleet)
    installed = {}
    monkeypatch.setattr(module.signal, "signal",
                        lambda sig, handler: installed.__setitem__(sig, handler))

    assert module.main() == 0
    for sig in (module.signal.SIGTERM, module.signal.SIGINT, module.signal.SIGHUP):
        assert installed[sig] is module._raise_on_signal
