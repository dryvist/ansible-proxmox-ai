"""Agent-created cron jobs adopt the profile's failure target before the assert.

Upstream v0.23.5 has no config-level default for failure_deliver, so a job an
agent created with `hermes cron create` (no --failure-deliver) carries no failure
routing and trips the coverage assert. The reconcile gives every UNMANAGED job
that lacks one the profile's failure target, strictly before the unchanged
coverage check. These are static checks over the role's task YAML and a jinja2
render of the new default, in the style of the other tests/hermes_agent tests.

The adoption tasks live in cron_unmanaged_failure_deliver.yml, included in place
immediately before the coverage check (cron_reconcile.yml is at its per-file token
budget, so the split is the repo's documented remedy). role_tasks() expands the
include, so execution order is asserted on the resolved list.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml
from jinja2 import Environment

from _role_files import role_defaults, role_tasks

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE = REPO_ROOT / "roles" / "hermes_agent"

CHECK_TASK = "Check every scheduled cron job carries a failure_deliver override"
ASSERT_TASK = "Assert every scheduled cron job carries a failure_deliver override"
INCLUDE_TASK = "Adopt unmanaged cron jobs into the profile failure routing"
READ_TASK = "Read unmanaged cron jobs that lack a failure_deliver override"
EDIT_TASK = "Give unmanaged cron jobs the profile failure target"
SET_FACT_TASK = "Collect the cron job names this role manages"
GATE = "hermes_agent_unmanaged_cron_failure_deliver | length > 0"
COVERAGE_GATE = "hermes_agent_cron_failure_deliver | length > 0"
SCAN_DEFAULT = "{{ hermes_agent_cron_missing_failure_deliver_scan }}"

NEW_FILE = ROLE / "tasks" / "cron_unmanaged_failure_deliver.yml"
NEW_TASKS = yaml.safe_load(NEW_FILE.read_text())
RECONCILE_TASKS = yaml.safe_load((ROLE / "tasks" / "cron_reconcile.yml").read_text())


def _flat() -> list[dict]:
    # cron_reconcile.yml with its includes expanded in real execution order.
    return role_tasks(ROLE, "cron_reconcile.yml")


def _by_name(tasks: list[dict], name: str) -> dict:
    for task in tasks:
        if task.get("name") == name:
            return task
    raise AssertionError(f"no task named {name!r}")


def _new_by_name(name: str) -> dict:
    return _by_name(NEW_TASKS, name)


def test_both_adoption_tasks_exist_before_the_coverage_check_with_the_same_gate() -> None:
    flat = _flat()
    names = [task.get("name") for task in flat]
    assert READ_TASK in names and EDIT_TASK in names
    check = names.index(CHECK_TASK)
    include = _by_name(RECONCILE_TASKS, INCLUDE_TASK)
    assert include["when"] == GATE
    # The managed-name fact, the read and the edit all run before the check.
    assert names.index(SET_FACT_TASK) < check
    assert names.index(READ_TASK) < check
    assert names.index(EDIT_TASK) < check
    assert names.index(READ_TASK) < names.index(EDIT_TASK)

    check_when = _by_name(flat, CHECK_TASK)["when"]
    assert check_when == COVERAGE_GATE
    for name in (SET_FACT_TASK, READ_TASK, EDIT_TASK):
        assert _by_name(flat, name)["when"] == GATE, name


def test_the_coverage_check_and_assert_are_unchanged() -> None:
    flat = _flat()
    check = _by_name(flat, CHECK_TASK)
    # Still the same read-only coverage probe, gated and check-mode-safe.
    assert check["changed_when"] is False
    assert check["check_mode"] is False
    argv = check["ansible.builtin.command"]["argv"]
    assert argv[2] == SCAN_DEFAULT
    assert argv[3] == "[]"
    assert "list_jobs" not in " ".join(argv)
    assert check["register"] == "hermes_agent_failure_deliver_coverage"

    assertion = _by_name(flat, ASSERT_TASK)
    assert assertion["ansible.builtin.assert"]["that"] == [
        "hermes_agent_failure_deliver_coverage.stdout | trim | length == 0"
    ]

    # Both commands call the shared scan default; its source retains the
    # list_jobs probe and failure_deliver filtering formerly inlined here.
    scan = role_defaults(ROLE)["hermes_agent_cron_missing_failure_deliver_scan"]
    assert "list_jobs(include_disabled=True)" in scan
    assert 'if not (j.get("failure_deliver") or "").strip()' in scan


def test_edit_uses_failure_deliver_with_the_new_profile_default() -> None:
    edit = _new_by_name(EDIT_TASK)
    command = edit["ansible.builtin.command"]
    assert "cron edit {{ item.id }}" in command
    assert "--failure-deliver {{ hermes_agent_unmanaged_cron_failure_deliver }}" in command
    # Same CLI path/env/become as the create/edit paths.
    assert "{{ hermes_agent_bin }} {{ hermes_agent_cli_profile_args | join(' ') }}" in command
    assert edit["environment"]["HERMES_HOME"] == "{{ hermes_agent_hermes_home }}"
    assert edit["become"] is True
    assert edit["become_user"] == "{{ hermes_agent_user }}"
    # Idempotent: only the jobs the read found missing are edited, each a change.
    assert edit["loop"] == "{{ (hermes_agent_unmanaged_cron_missing.stdout | trim | default('[]', true)) | from_json }}"
    assert edit["changed_when"] is True


def test_read_filters_empty_failure_deliver_and_unmanaged_names_via_argv() -> None:
    read = _new_by_name(READ_TASK)
    argv = read["ansible.builtin.command"]["argv"]
    assert argv[0] == "{{ hermes_agent_venv_python }}"
    assert argv[1] == "-c"
    assert argv[2] == SCAN_DEFAULT
    # It uses the shared scan default, without embedding a second copy of the
    # scan implementation in the task command.
    assert "list_jobs" not in " ".join(argv)
    # ... and on names outside the managed set, which arrives as ONE JSON argv
    # argument (sys.argv[1] under `python -c`), never interpolated into the code.
    assert argv[3] == "{{ hermes_agent_managed_cron_names | to_json }}"
    scan = role_defaults(ROLE)["hermes_agent_cron_missing_failure_deliver_scan"]
    assert "excluded = set(json.loads(sys.argv[1]))" in scan
    assert 'and (j.get("name") or "") not in excluded' in scan
    assert "{{" not in scan, "managed names must not be interpolated into the code"
    assert "hermes_agent_managed_cron_names" not in scan
    # Read-only, and a check run still reads the live value.
    assert read["changed_when"] is False
    assert read["check_mode"] is False
    assert read["register"] == "hermes_agent_unmanaged_cron_missing"
    assert read["environment"]["HERMES_HOME"] == "{{ hermes_agent_hermes_home }}"
    assert read["args"]["chdir"] == "{{ hermes_agent_install_dir }}"
    assert read["become"] is True
    assert read["become_user"] == "{{ hermes_agent_user }}"


def test_managed_set_is_built_from_role_sources_not_hardcoded_names() -> None:
    facts = [t for t in NEW_TASKS if "ansible.builtin.set_fact" in t]
    assert len(facts) == 1
    expr = facts[0]["ansible.builtin.set_fact"]["hermes_agent_managed_cron_names"]
    # Every managed-name source the role reconciles is referenced by variable.
    for source in (
        "hermes_agent_direct_cron_jobs",
        "hermes_agent_triage_jobs",
        "hermes_agent_splunk_status_digest_cron_name",
        "hermes_agent_kanban_digest_cron_name",
        "hermes_agent_wired_trajectory_cron_name",
        "hermes_agent_cron_failure_rollup_cron_name",
        "hermes_agent_pr_reconcile_cron_name",
        "hermes_agent_repo_crawl_cron_name",
        "hermes_agent_superseded_digest_cron_name",
        "map(attribute='supersedes')",
        "hermes_agent_superseded_kanban_enqueuer_cron_names",
    ):
        assert source in expr, source

    # No concrete job name is hardcoded in the new task file's code. Match whole
    # tokens (not substrings, so a job named e.g. "review" cannot match "preview")
    # and skip comment lines, which describe the sources in prose.
    defaults = role_defaults(ROLE)
    env = Environment(autoescape=False)  # noqa: S701
    concrete: set[str] = set()
    for key, value in defaults.items():
        if key.endswith("_cron_name") and isinstance(value, str) and "{{" not in value:
            concrete.add(value)
    concrete.update(job["name"] for job in defaults["hermes_agent_triage_jobs"])
    concrete.update(
        env.from_string(job["name"]).render(**defaults)
        for job in defaults["hermes_agent_direct_cron_jobs"]
    )
    code = "\n".join(
        line for line in NEW_FILE.read_text().splitlines()
        if not line.lstrip().startswith("#")
    )
    leaked = sorted(
        name for name in concrete
        if name and re.search(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])", code)
    )
    assert not leaked, f"hardcoded job names in {NEW_FILE.name}: {leaked}"

    # The managed list's only literals are attribute and test names, never job names.
    literals = set(re.findall(r"'([^']*)'|\"([^\"]*)\"", expr))
    quoted = {a or b for a, b in literals}
    allowed = {"name", "supersedes", "defined"}
    assert quoted <= allowed, f"unexpected literals in the managed set: {quoted}"


def test_default_follows_the_profile_identity() -> None:
    defaults = role_defaults(ROLE)
    expr = defaults["hermes_agent_unmanaged_cron_failure_deliver"]
    env = Environment(autoescape=False)  # noqa: S701

    # Non-donna identity takes the shared cron failure target.
    non_donna = {
        "hermes_agent_identity": "hermes",
        "hermes_agent_cron_failure_deliver": "slack:C_ISSUES",
        "hermes_agent_donna_failure_deliver": "local",
    }
    assert env.from_string(expr).render(**non_donna) == "slack:C_ISSUES"

    # Donna takes her own failure target, not the shared one.
    donna = {
        "hermes_agent_identity": "donna",
        "hermes_agent_cron_failure_deliver": "slack:C_ISSUES",
        "hermes_agent_donna_failure_deliver": "slack:C_ALERTS",
    }
    assert env.from_string(expr).render(**donna) == "slack:C_ALERTS"

    # An unset identity falls back to hermes (non-donna).
    unset = {
        "hermes_agent_cron_failure_deliver": "slack:C_ISSUES",
        "hermes_agent_donna_failure_deliver": "local",
    }
    assert env.from_string(expr).render(**unset) == "slack:C_ISSUES"


def test_cron_failure_route_defaults_live_in_their_own_file() -> None:
    defaults_dir = ROLE / "defaults" / "main"
    own = (defaults_dir / "20b-cron-failure-deliver.yml").read_text()
    shared = (defaults_dir / "20-brain-and-slack.yml").read_text()
    assert "hermes_agent_cron_failure_deliver:" in shared
    for name in ("hermes_agent_unmanaged_cron_failure_deliver", "hermes_agent_cron_missing_failure_deliver_scan"):
        assert f"\n{name}:" in own
        assert f"\n{name}:" not in shared


if __name__ == "__main__":
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            _fn()
            print(f"ok  {_name}")
    print("all checks passed")
