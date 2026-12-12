"""Script-fed enqueuer crons of a guarded identity never deliver, or fail, to its main channel.

reconcile_enqueuer_cron.yml includes the same guard as the direct path, with the
enqueuer's resolved deliver and the shared failure channel. Ownership comes from the
roster's system mapping, so these fixtures map the splunk system to the fixture identity.
"""
import pytest

from _cron_targets_shared import DEFAULTS, FIXTURE, ISSUES, MAIN, _base, _enqueuer, _enqueuer_passes, _value

OWNED = {"splunk": FIXTURE}


def _enqueuer_job(**fields):
    return {"name": "splunk-status-digest", "system": "splunk", "enabled": True, **fields}


def test_an_enqueuer_failure_names_the_job_and_the_rejected_entry():
    message, _ = _enqueuer(_enqueuer_job(deliver="slack:C0EXAMPLEALL:1700.1"), owners=OWNED)
    assert message is not None
    assert "splunk-status-digest" in message and "slack:C0EXAMPLEALL:1700.1" in message


# The hermes-private Splunk channel no longer defaults to its home channel. A digest that still
# lands on home through a fallback is refused by the same guard.


HERMES_PRIVATE = {"splunk": "hermes-private"}
# The three Splunk jobs of an identity: the status digest, the triage digests and the trajectory watch.
SPLUNK_CHANNELS = [
    "hermes_agent_splunk_status_digest_channel",
    "hermes_agent_triage_channel",
    "hermes_agent_wired_trajectory_channel",
]


def _splunk_channel(name, splunk_channel=""):
    """The channel a Splunk job of hermes-private resolves to; an empty splunk_channel is an unset variable."""
    context = _base({}, "hermes-private", MAIN, f"slack:{ISSUES}", {}, {})
    context["hermes_agent_slack_splunk_channel"] = splunk_channel
    return _value(DEFAULTS[name], context)


def test_the_refusal_for_a_hermes_private_splunk_job_names_the_splunk_channel_setting():
    message, _ = _enqueuer(_enqueuer_job(deliver=f"slack:{MAIN}"), identity="hermes-private",
                           owners=HERMES_PRIVATE)
    assert "SLACK_HERMES_PRIVATE_SPLUNK_CHANNEL" in message
