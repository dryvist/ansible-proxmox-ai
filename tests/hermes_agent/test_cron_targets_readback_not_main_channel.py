"""An installed direct cron job with a refused main-channel target is changed by a reversible means
where one exists, then read back from the job store; nothing is judged from an exit code or a
store that cannot be parsed.

Delivery and failure targets are edited to local by id, then each target separately, and only
then is the job withdrawn. A refused healthy footer is prompt text no cron edit reaches, so that
job is withdrawn. The job is never paused: the brain watchdog resumes paused jobs.
"""
from _cron_targets_shared import GUARD_FILE, MAIN, READBACK_FILE, ROLE, _direct, _job, _task, _tasks, _value

JOB_ID = "3f2a9c1d7e40"
ACTIVE = f"  {JOB_ID} [active]\n    Name:      pulse\n"
PAUSED = f"  {JOB_ID} [paused]\n    Name:      pulse\n"
CLEAN = [{"id": JOB_ID, "name": "pulse", "deliver": "local", "failure_deliver": "local"}]
HOME = [{"id": JOB_ID, "name": "pulse", "deliver": f"slack:{MAIN}", "failure_deliver": "local"}]
LOG = [{"id": JOB_ID, "name": "pulse", "deliver": "log", "failure_deliver": "local"}]
PARTLY = [{"id": JOB_ID, "name": "pulse", "deliver": "local", "failure_deliver": "slack:C0EXAMPLEALL"}]
MISSING_FAILURE_KEY = [{"id": JOB_ID, "name": "pulse", "deliver": "local"}]
GONE = []
REFUSED = "has a target the main-channel rule does not allow"
DELIVERY = dict(deliver=f"slack:{MAIN}", failure_deliver="local")
FOOTER = dict(deliver="local", failure_deliver="local", channel_when_healthy=f"slack:{MAIN}")
EDIT_BOTH = "Edit the installed job to local delivery and failure"
EDIT_DELIVERY = "Edit the installed job's delivery target to local"
EDIT_FAILURE = "Edit the installed job's failure target to local"


def _cron_commands(context):
    return context.get("commands", [])


# Finding 1: a refused footer withdraws the whole job; no edit runs, and nothing is paused.


# Finding 2: a read-back that does not prove the change falls back, then withdraws, then fails closed.


def test_the_failed_path_asks_no_one_to_act_and_names_what_was_last_read_back():
    message, _ = _direct(_job(**DELIVERY), listing=ACTIVE, reads=[LOG, LOG, LOG])
    assert "Last read back: deliver=log, failure_deliver=local" in message


# Finding 3: only exactly local on both fields is a read-back that clears the job.


def test_a_cleared_read_back_message_says_what_was_read_back():
    message, _ = _direct(_job(**DELIVERY), listing=ACTIVE, reads=[CLEAN])
    assert "its read-back shows deliver=local, failure_deliver=local" in message


# Finding 4: an unreadable or unparseable store fails the play; it is never read as absent.
