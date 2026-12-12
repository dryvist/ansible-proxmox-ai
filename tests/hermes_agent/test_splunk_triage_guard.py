"""Self-check for the cron markup guard and the triage job config's own shape.

Split from test_splunk_triage.py to stay under the token budget — see
_splunk_triage_shared.py for the loaded template/guard fixtures and
test_splunk_triage_novelty.py for the per-day novelty and escalation-ladder
contract this leaves behind.

Runs bare (`python3 tests/hermes_agent/test_splunk_triage_guard.py`) or under
pytest. Plain asserts, no fixtures, no framework.
"""

from _collection_paths import hermes_role_root
import itertools
from pathlib import Path

from _role_files import role_defaults
from _splunk_triage_shared import (
    FIXTURE_CONFIG,
    GUARD,
    JOB,
    KNOWN_INDEXES,
    REPO_ROOT,
    STATE_DIR,
    at,
    load_triage_module,
    rows,
)

# --- contract 1: tool-call markup never reaches delivery ---------------------


# --- no cron name may be a substring of another ------------------------------


def test_no_reconciled_cron_name_is_a_substring_of_another_job():
    """Both reconcilers test job existence with `name in cron_list_stdout`.

    A RECONCILED name contained in some other job's name therefore reads as
    already-present, and the drift branch fires `cron remove` for a job that
    does not exist — failing the converge on a fresh guest.

    Caught for real: naming the script job `splunk-error-triage` put it inside
    the paused `splunk-error-triage-v2`, which `cron list --all` still prints.

    Only reconciled names are checked against the full universe of names that
    can appear in that listing. There is no Kanban card fleet left to enqueue
    at all (18/18 native-cron reframe), and the superseded-removal list
    matches with exact membership, not substring — not a hazard here.
    """
    defaults = role_defaults(hermes_role_root("hermes_agent"))
    direct = {job["name"] for job in defaults["hermes_agent_direct_cron_jobs"]}
    triage = {job["name"] for job in defaults["hermes_agent_triage_jobs"]}
    # hermes_agent_kanban_safety_net_cron_name is DELETED (native-cron
    # reframe removed the whole safety-net job); 'kanban-enqueue-safety-net'
    # survives only as a literal in hermes_agent_superseded_kanban_enqueuer_cron_names
    # (a name to remove-if-present, never reconciled), so it belongs in the
    # universe set below, not in the reconciled set here.
    scripts = triage | {
        defaults["hermes_agent_splunk_status_digest_cron_name"],
        defaults["hermes_agent_kanban_digest_cron_name"],
    }
    reconciled = direct | scripts
    # Everything `cron list --all` can print, including paused/superseded jobs.
    universe = (reconciled
                | {job["supersedes"] for job in defaults["hermes_agent_triage_jobs"]}
                | {v for k, v in defaults.items()
                   if k.endswith("_cron_name") and isinstance(v, str)})
    collisions = [(r, n) for r, n in itertools.product(sorted(reconciled), sorted(universe))
                  if r != n and r in n]
    assert not collisions, f"reconciled cron name(s) contained in another job's name: {collisions}"


if __name__ == "__main__":
    passed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            passed += 1
            print(f"ok  {name}")
    print(f"\n{passed} checks passed")
