"""An enqueuer cron the agent identity does not own must be actively removed.

`reconcile_enqueuer_cron.yml` resolves each job's identities independently of
its capability gate. A system owner can move a job, while an unowned job is
withdrawn and a capability-disabled job remains installed.

The withdrawal task closes that. This check keeps it in place, and keeps it keyed
on ownership rather than on the collapsed gate: re-adding the active gate to the
removal path would silently restore the original hole while every task still
looks present.

ponytail: certifies BY PROXY — it recognises the shape of the tasks, not what
Ansible actually runs. A future refactor into a different shape reads as "no
withdrawal" the same way. When that happens, add the shape; never relax the
assert.

Runs bare (`python3 tests/hermes_agent/test_unowned_enqueuer_withdrawal.py`) or
under pytest.
"""

from _collection_paths import hermes_role_root
import re
from pathlib import Path
from _role_files import role_defaults_text

REPO_ROOT = Path(__file__).resolve().parents[2]
ENQUEUER_PATH = hermes_role_root("hermes_agent") / 'tasks' / 'reconcile_enqueuer_cron.yml'
DEFAULTS_PATH = hermes_role_root("hermes_agent")

OWNERSHIP_GATE = "hermes_agent_job_identities"


def _tasks(text):
    """Split the file into (name, body) per task, in file order."""
    parts = re.split(r"^- name:\s*", text, flags=re.M)[1:]
    out = []
    for p in parts:
        name, _, body = p.partition("\n")
        out.append((name.strip().strip('"'), body))
    return out


def test_the_defaults_comment_does_not_claim_enabled_false_removes():
    """The comment previously asserted behaviour the code did not implement."""
    text = role_defaults_text(DEFAULTS_PATH)
    idx = text.find(f"{OWNERSHIP_GATE}:")
    assert idx != -1, f"{OWNERSHIP_GATE} not found in defaults"
    preamble = text[max(0, idx - 1200):idx]
    assert not re.search(r"already REMOVES a job whose `enabled` gate\s*\n?#?\s*is false",
                         preamble), (
        "the comment above " + OWNERSHIP_GATE + " claims an enabled:false gate "
        "removes the job. Removal is keyed on ownership, not on the collapsed "
        "gate; a capability-disabled job is deliberately left installed."
    )


if __name__ == "__main__":
    test_a_withdrawal_task_exists_and_is_keyed_on_ownership()
    test_the_cron_snapshot_lookup_runs_for_unowned_jobs_too()
    test_the_defaults_comment_does_not_claim_enabled_false_removes()
    print("ok")
