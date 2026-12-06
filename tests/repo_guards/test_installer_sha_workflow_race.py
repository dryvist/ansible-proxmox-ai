"""The installer SHA workflow must compare against the checked-out file."""

from __future__ import annotations

import os
import subprocess
from base64 import b64encode
from pathlib import Path

import pytest
import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = REPO_ROOT / ".github/workflows/fix-installer-sha.yml"
INSTALLER_FILE = "roles/hermes_agent/defaults/main/10-installer-and-bundles.yml"
HINDSIGHT_PLUGIN_FILE = "roles/hermes_agent/defaults/main/155-plugins.yml"


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(repo), *args], text=True
    ).strip()


@pytest.mark.parametrize("branch_moves", [True, False], ids=["branch-moved", "branch-unchanged"])
def test_installer_fix_uses_event_checkout_blob_after_branch_moves(tmp_path: Path, branch_moves: bool) -> None:
    workflow = yaml.safe_load(WORKFLOW.read_text())
    steps = workflow["jobs"]["fix"]["steps"]
    checkout_step = next(step for step in steps if step.get("name") == "Checkout the PR branch")
    commit_step = next(
        step for step in steps if step.get("name") == "Commit the fix onto the Renovate branch"
    )
    shell_script = commit_step["run"]
    commit_commands = [line.strip() for line in shell_script.splitlines()]

    assert checkout_step["with"]["ref"] == "${{ github.event.pull_request.head.sha }}"
    assert 'current_sha=$(git rev-parse "HEAD:${FILE}")' in commit_commands
    assert any(line.startswith('-f sha="$current_sha"') for line in commit_commands)
    assert '-f branch="$BRANCH"' in commit_commands
    assert "contents/${FILE}?ref=${BRANCH}" not in shell_script

    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "--initial-branch=renovate/test")
    _git(repo, "config", "user.name", "Workflow contract test")
    _git(repo, "config", "user.email", "workflow-contract")

    installer = repo / INSTALLER_FILE
    installer.parent.mkdir(parents=True)
    installer.write_text('hermes_agent_version: "1.0.0"\n')
    _git(repo, "add", INSTALLER_FILE)
    _git(repo, "commit", "-m", "test: create event checkout")
    event_head = _git(repo, "rev-parse", "HEAD")
    event_blob = _git(repo, "rev-parse", f"{event_head}:{INSTALLER_FILE}")

    if branch_moves:
        installer.write_text('hermes_agent_version: "2.0.0"\n')
        _git(repo, "commit", "-am", "test: simulate concurrent branch update")
    branch_head_blob = _git(repo, "rev-parse", f"HEAD:{INSTALLER_FILE}")
    assert (branch_head_blob != event_blob) is branch_moves

    # actions/checkout pins the event SHA, then the checksum step changes the
    # worktree file before the Contents API write.
    _git(repo, "checkout", "--detach", event_head)
    installer.write_text(
        'hermes_agent_version: "1.0.0"\nhermes_agent_installer_sha256: "'
        + "b" * 64
        + '"\n'
    )
    checked_out_blob = _git(repo, "rev-parse", f"HEAD:{INSTALLER_FILE}")
    branch_blob = _git(repo, "rev-parse", f"refs/heads/renovate/test:{INSTALLER_FILE}")
    assert branch_blob == branch_head_blob
    assert checked_out_blob == event_blob

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    writes = tmp_path / "accepted-content"
    gh = bin_dir / "gh"
    gh.write_text(
        """#!/bin/sh
set -eu
route=$2
shift 2
case "$route" in
  *'?ref='*)
    git -C "$GH_STUB_REPO" rev-parse "refs/heads/$BRANCH:$FILE"
    exit 0
    ;;
esac
method=GET
expected_sha=
content=
while [ "$#" -gt 0 ]; do
  case "$1" in
    -X) method=$2; shift 2 ;;
    -f)
      field=${2%%=*}
      value=${2#*=}
      case "$field" in
        sha) expected_sha=$value ;;
        content) content=$value ;;
      esac
      shift 2
      ;;
    *) shift ;;
  esac
done
current_sha=$(git -C "$GH_STUB_REPO" rev-parse "refs/heads/$BRANCH:$FILE")
if [ "$method" != PUT ]; then
  echo "unexpected method: $method" >&2
  exit 2
fi
if [ "$expected_sha" != "$current_sha" ]; then
  echo "409 Conflict" >&2
  exit 22
fi
printf '%s' "$content" > "$GH_STUB_WRITES"
""",
        encoding="utf-8",
    )
    gh.chmod(0o755)
    base64 = bin_dir / "base64"
    base64.write_text(
        "#!/bin/sh\nset -eu\n[ \"$1\" = -w0 ]\n/usr/bin/base64 < \"$2\" | tr -d '\\n'\n",
        encoding="utf-8",
    )
    base64.chmod(0o755)
    environment = os.environ | {
        "PATH": f"{bin_dir}:{os.environ['PATH']}",
        "FILE": INSTALLER_FILE,
        "BRANCH": "renovate/test",
        "GITHUB_REPOSITORY": "test-owner/test-repository",
        "GH_STUB_REPO": str(repo),
        "GH_STUB_WRITES": str(writes),
    }

    result = subprocess.run(
        ["bash", "-e", "-c", shell_script],
        cwd=repo,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    if branch_moves:
        assert result.returncode != 0, result.stdout
        assert "409 Conflict" in result.stderr
        assert not writes.exists()
        assert _git(repo, "rev-parse", f"refs/heads/renovate/test:{INSTALLER_FILE}") == branch_head_blob
    else:
        assert result.returncode == 0, result.stderr
        assert writes.read_text() == b64encode(installer.read_bytes()).decode()


def test_hindsight_plugin_pin_is_watched_and_allowlisted_for_checksum_fix() -> None:
    workflow = yaml.safe_load(WORKFLOW.read_text())
    pull_request = workflow.get("on", workflow.get(True))["pull_request"]
    commit_step = next(
        step for step in workflow["jobs"]["fix"]["steps"]
        if step.get("name") == "Commit the fix onto the Renovate branch"
    )
    assert HINDSIGHT_PLUGIN_FILE in pull_request["paths"]
    assert HINDSIGHT_PLUGIN_FILE in commit_step["run"]


DIFY_PIN_FILE = "roles/dify_docker/vars/agent_dsls.yml"
DIFY_FIXTURE_DIR = "tests/dify_docker/fixtures"


def test_dify_manifest_pin_is_watched_refreshed_and_allowlisted() -> None:
    workflow = yaml.safe_load(WORKFLOW.read_text())
    pull_request = workflow.get("on", workflow.get(True))["pull_request"]
    steps = workflow["jobs"]["fix"]["steps"]
    recompute = next(step for step in steps if step.get("name") == "Recompute the checksum")
    commit_step = next(
        step for step in steps if step.get("name") == "Commit the fix onto the Renovate branch"
    )
    assert DIFY_PIN_FILE in pull_request["paths"]
    assert "python3 scripts/update_dify_manifest_pin.py" in recompute["run"]
    assert DIFY_PIN_FILE in commit_step["run"]
    assert f"{DIFY_FIXTURE_DIR}/agent-dsl-manifest-*.json" in commit_step["run"]


def test_dify_bump_commits_new_fixture_then_pin_then_deletes_stale_fixture(tmp_path: Path) -> None:
    workflow = yaml.safe_load(WORKFLOW.read_text())
    commit_step = next(
        step for step in workflow["jobs"]["fix"]["steps"]
        if step.get("name") == "Commit the fix onto the Renovate branch"
    )
    old_fixture = f"{DIFY_FIXTURE_DIR}/agent-dsl-manifest-{'a' * 40}.json"
    new_fixture = f"{DIFY_FIXTURE_DIR}/agent-dsl-manifest-{'b' * 40}.json"

    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "--initial-branch=renovate/test")
    _git(repo, "config", "user.name", "Workflow contract test")
    _git(repo, "config", "user.email", "workflow-contract")
    (repo / DIFY_PIN_FILE).parent.mkdir(parents=True)
    (repo / DIFY_PIN_FILE).write_text(f"dify_docker_agent_dsl_commit: {'b' * 40}\n")
    (repo / DIFY_FIXTURE_DIR).mkdir(parents=True)
    (repo / old_fixture).write_text("[]\n")
    _git(repo, "add", "--all")
    _git(repo, "commit", "-m", "test: Renovate bumped the commit")
    pin_blob = _git(repo, "rev-parse", f"HEAD:{DIFY_PIN_FILE}")
    old_blob = _git(repo, "rev-parse", f"HEAD:{old_fixture}")

    # What update_dify_manifest_pin.py leaves in the worktree.
    (repo / DIFY_PIN_FILE).write_text(
        f"dify_docker_agent_dsl_commit: {'b' * 40}\n"
        f"dify_docker_agent_dsl_manifest_sha256: {'c' * 64}\n"
    )
    (repo / new_fixture).write_text('[{"name": "a", "path": "a", "sha256": "d"}]\n')
    (repo / old_fixture).unlink()

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    calls = tmp_path / "calls"
    gh = bin_dir / "gh"
    gh.write_text(
        """#!/bin/sh
set -eu
route=$2
shift 2
method=GET
sha=-
while [ "$#" -gt 0 ]; do
  case "$1" in
    -X) method=$2; shift 2 ;;
    -f)
      case "${2%%=*}" in sha) sha=${2#*=} ;; esac
      shift 2
      ;;
    *) shift ;;
  esac
done
printf '%s %s %s\\n' "$method" "${route#repos/o/r/contents/}" "$sha" >> "$GH_CALLS"
""",
        encoding="utf-8",
    )
    gh.chmod(0o755)
    environment = os.environ | {
        "PATH": f"{bin_dir}:{os.environ['PATH']}",
        "BRANCH": "renovate/test",
        "GITHUB_REPOSITORY": "o/r",
        "GH_CALLS": str(calls),
    }

    result = subprocess.run(
        ["bash", "-e", "-c", commit_step["run"]],
        cwd=repo,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert calls.read_text().splitlines() == [
        f"PUT {new_fixture} -",
        f"PUT {DIFY_PIN_FILE} {pin_blob}",
        f"DELETE {old_fixture} {old_blob}",
    ]


def test_commit_step_refuses_a_file_outside_the_pin_allowlist(tmp_path: Path) -> None:
    workflow = yaml.safe_load(WORKFLOW.read_text())
    commit_step = next(
        step for step in workflow["jobs"]["fix"]["steps"]
        if step.get("name") == "Commit the fix onto the Renovate branch"
    )
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "--initial-branch=renovate/test")
    _git(repo, "config", "user.name", "Workflow contract test")
    _git(repo, "config", "user.email", "workflow-contract")
    (repo / "README.md").write_text("a\n")
    _git(repo, "add", "--all")
    _git(repo, "commit", "-m", "test: base")
    (repo / "README.md").write_text("b\n")

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    gh = bin_dir / "gh"
    gh.write_text("#!/bin/sh\necho called >&2\nexit 9\n", encoding="utf-8")
    gh.chmod(0o755)
    result = subprocess.run(
        ["bash", "-e", "-c", commit_step["run"]],
        cwd=repo,
        env=os.environ | {"PATH": f"{bin_dir}:{os.environ['PATH']}", "BRANCH": "b", "GITHUB_REPOSITORY": "o/r"},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "Unexpected checksum file: README.md" in result.stderr
    assert "called" not in result.stderr


def test_fixer_runs_queue_instead_of_cancelling_their_own_commits() -> None:
    workflow = yaml.safe_load(WORKFLOW.read_text())

    assert workflow["concurrency"]["cancel-in-progress"] is False


def test_manifest_fetch_failure_keeps_installer_fixes(tmp_path: Path) -> None:
    workflow = yaml.safe_load(WORKFLOW.read_text())
    steps = workflow["jobs"]["fix"]["steps"]
    fix_step = next(step for step in steps if step.get("name") == "Recompute the checksum")
    fail_step = next(
        step for step in steps
        if step.get("name") == "Fail if the manifest pin could not be refreshed"
    )

    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "--initial-branch=renovate/test")
    _git(repo, "config", "user.name", "Workflow contract test")
    _git(repo, "config", "user.email", "workflow-contract")
    (repo / INSTALLER_FILE).parent.mkdir(parents=True)
    (repo / INSTALLER_FILE).write_text("sha256: old\n")
    fixer = repo / ".github/scripts/check-installer-sha.sh"
    fixer.parent.mkdir(parents=True)
    fixer.write_text(f"#!/bin/sh\nprintf 'sha256: new\\n' > {INSTALLER_FILE}\n")
    fixer.chmod(0o755)
    _git(repo, "add", "--all")
    _git(repo, "commit", "-m", "test: Renovate bumped an installer")

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    attempts = tmp_path / "attempts"
    (bin_dir / "python3").write_text(f"#!/bin/sh\necho try >> {attempts}\nexit 1\n")
    (bin_dir / "sleep").write_text("#!/bin/sh\nexit 0\n")
    for stub in ("python3", "sleep"):
        (bin_dir / stub).chmod(0o755)
    output = tmp_path / "output"
    environment = os.environ | {
        "PATH": f"{bin_dir}:{os.environ['PATH']}",
        "GITHUB_OUTPUT": str(output),
    }

    result = subprocess.run(
        ["bash", "-e", "-c", fix_step["run"]],
        cwd=repo,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert len(attempts.read_text().splitlines()) == 3
    assert output.read_text().splitlines() == ["manifest_fixed=false", "changed=true"]
    assert _git(repo, "diff", "--cached", "--name-only") == INSTALLER_FILE
    assert fail_step["if"] == "steps.fix.outputs.manifest_fixed != 'true'"
