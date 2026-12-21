from __future__ import annotations

import json
import re
from collections.abc import Mapping
from pathlib import Path

import pytest
import yaml

CI_GATE = Path(__file__).parents[1] / ".github/workflows/ci-gate.yml"
WORKFLOWS = Path(__file__).parents[1] / ".github/workflows"


def _job_steps(workflow: str, job: str) -> list[dict]:
    """A job's steps with local composite actions (`uses: ./...`) expanded in place."""
    def expand(steps: list[dict]) -> list[dict]:
        out = []
        for step in steps:
            uses = step.get("uses", "")
            if uses.startswith("./"):
                action = yaml.safe_load((WORKFLOWS.parents[1] / uses / "action.yml").read_text())
                out.extend(expand(action["runs"]["steps"]))
            else:
                out.append(step)
        return out
    return expand(yaml.safe_load((WORKFLOWS / workflow).read_text())["jobs"][job]["steps"])


def test_agent_ci_fix_runs_only_for_pull_request_ci_gate_runs() -> None:
    job = yaml.safe_load((WORKFLOWS / "agent-ci-fix.yml").read_text())["jobs"]["ci-fix"]
    assert "vars.AI_AGENT_CI_FIX_ENABLED == 'true'" in job["if"]
    assert "github.event.workflow_run.event == 'pull_request'" in job["if"]


@pytest.mark.parametrize("workflow", ["agent-ci-fix.yml", "agent-pr-review-responder.yml"])
def test_agent_workflows_use_the_central_v2_callee(workflow: str) -> None:
    jobs = yaml.safe_load((WORKFLOWS / workflow).read_text())["jobs"].values()
    uses = [job["uses"] for job in jobs if "uses" in job]
    assert uses
    assert all(re.fullmatch(r"JacobPEvans/.github-ai/\.github/workflows/[\w.-]+@v2", ref)
               for ref in uses), uses


def test_installer_recompute_authenticates_checksum_requests() -> None:
    steps = yaml.safe_load((WORKFLOWS / "fix-installer-sha.yml").read_text())["jobs"]["fix"]["steps"]
    recompute = next(step for step in steps if step.get("name") == "Recompute the checksum")
    assert recompute["env"]["GITHUB_TOKEN"] == "${{ github.token }}"


def test_nix_installs_whenever_the_agent_guest_test_runs() -> None:
    steps = yaml.safe_load((WORKFLOWS / "_data-contract.yml").read_text())["jobs"]["syntax-check"]["steps"]
    nix = next(step for step in steps if step.get("name") == "Install Nix")
    agent_guest = next(step for step in steps
                       if step.get("name") == "Verify agent_guest residual deny contract")
    assert nix["if"] == agent_guest["if"]


def test_report_step_reads_no_unused_selection_env() -> None:
    steps = yaml.safe_load(CI_GATE.read_text())["jobs"]["contract-scope"]["steps"]
    report = next(step for step in steps if step.get("name") == "Report the selected contract scope")
    assert "SELECTED" not in report["env"]


def test_ci_gate_header_names_the_contract_scope_gate() -> None:
    lines = CI_GATE.read_text().splitlines()
    header = "\n".join(lines[: lines.index("name: CI Gate")])
    assert "contract-scope" in header
    assert "All local jobs" not in header


def test_push_events_skip_focused_molecule_but_not_focused_contract() -> None:
    jobs = yaml.safe_load(CI_GATE.read_text())["jobs"]
    assert "github.event_name == 'pull_request'" in jobs["molecule-select"]["if"]
    assert "github.event_name != 'push'" not in jobs["data-contract"]["if"]


PROMOTION_TIMEOUT = (
    "${{ (github.event_name == 'pull_request' && github.event.pull_request.base.ref == 'main' "
    "&& github.event.pull_request.head.ref == 'develop' "
    "&& github.event.pull_request.head.repo.full_name == github.repository) && 60 || 10 }}"
)


def _context(
    event: str, base: str | None = None, head: str | None = None, head_repo: str | None = None
) -> dict[str, str | None]:
    return {
        "github.event_name": event,
        "github.event.pull_request.base.ref": base,
        "github.event.pull_request.head.ref": head,
        "github.event.pull_request.head.repo.full_name": head_repo,
        "github.repository": "owner/repo",
    }


def _evaluate_timeout(expression: str, context: Mapping[str, str | int | None]) -> object:
    # Substitute the context values, then map the expression's && and || onto Python's and/or.
    body = expression.removeprefix("${{").removesuffix("}}")
    for key, value in context.items():
        body = body.replace(key, repr(value))
    return eval(body.replace("&&", " and ").replace("||", " or "), {"__builtins__": {}}, {})


@pytest.mark.parametrize(("context", "expected"), [
    (_context("pull_request", "main", "develop", "owner/repo"), 60),
    (_context("pull_request", "main", "develop", "fork/ansible-proxmox-ai"), 10),
    (_context("pull_request", "main", "release-please--branches--main", "owner/repo"), 10),
    (_context("pull_request", "main", "hotfix/fix-x", "owner/repo"), 10),
    (_context("pull_request", "develop", "feature/x", "owner/repo"), 10),
    (_context("push"), 10),
])
def test_promotion_timeout_is_sixty_only_for_same_repo_develop_into_main(
    context: dict[str, str | None], expected: int
) -> None:
    assert _evaluate_timeout(PROMOTION_TIMEOUT, context) == expected


ROUTER_TIMEOUT = "${{ inputs.timeout_minutes < 30 && 30 || inputs.timeout_minutes }}"
ROUTER_DEPENDENCIES_TIMEOUT = "${{ github.event_name == 'pull_request' && 5 || inputs.timeout_minutes }}"
# The broad pytest job documents a timeout-exception: the full suite takes up to 15 minutes on hosted runners.
ROLE_SELF_CHECKS_TIMEOUT = "${{ github.event_name == 'pull_request' && 25 || inputs.timeout_minutes }}"
# The merge gate only aggregates results, so it takes the shared policy's five-minute PR cap.
GATE_TIMEOUT = "${{ github.event_name == 'pull_request' && 5 || 10 }}"


@pytest.mark.parametrize(("caller", "expected"), [(15, 30), (60, 60)])
def test_router_contract_timeout_is_thirty_or_preserves_the_caller(caller: int, expected: int) -> None:
    assert _evaluate_timeout(ROUTER_TIMEOUT, {"inputs.timeout_minutes": caller}) == expected


@pytest.mark.parametrize(("event", "caller", "expected"), [
    ("pull_request", 10, 5),
    ("workflow_call", 60, 60),
])
def test_router_contract_dependency_timeout_is_five_for_pull_requests(
    event: str, caller: int, expected: int
) -> None:
    context = {"github.event_name": event, "inputs.timeout_minutes": caller}
    assert _evaluate_timeout(ROUTER_DEPENDENCIES_TIMEOUT, context) == expected


@pytest.mark.parametrize("path", sorted(WORKFLOWS.glob("*.yml")), ids=lambda path: path.name)
def test_every_runner_job_takes_the_promotion_timeout(path: Path) -> None:
    for name, job in yaml.safe_load(path.read_text())["jobs"].items():
        if "runs-on" in job and (path.name, name) != ("fix-installer-sha.yml", "fix"):
            value = " ".join(str(job.get("timeout-minutes")).split())
            allowed = {
                ("_molecule-select.yml", "select"): "5",
                ("_lane-alias-parity.yml", "lane-alias-names"): "5",
                ("_hermes-upstream-compat.yml", "select"): "5",
                ("_hermes-upstream-compat.yml", "apply"): "10",
                ("_llm-router-contract.yml", "router-contract-dependencies"): ROUTER_DEPENDENCIES_TIMEOUT,
                ("_llm-router-contract.yml", "llm-router-contract"): ROUTER_TIMEOUT,
                ("_data-contract.yml", "role-self-checks"): ROLE_SELF_CHECKS_TIMEOUT,
                ("ci-gate.yml", "gate"): GATE_TIMEOUT,
                ("chat-ui-image.yml", name): GATE_TIMEOUT,
                ("gateway-falsifier.yml", name): GATE_TIMEOUT,
            }.get((path.name, name))
            allowed = {allowed} if allowed else {PROMOTION_TIMEOUT, "${{ inputs.timeout_minutes }}"}
            assert value in allowed, f"{path.name}:{name}"


def test_reusable_calls_forward_the_timeout_input() -> None:
    jobs = yaml.safe_load(CI_GATE.read_text())["jobs"]
    for name in ("data-contract",):
        timeout = " ".join(jobs[name]["with"]["timeout_minutes"].split())
        assert timeout == PROMOTION_TIMEOUT.replace("|| 10", "|| 15"), name
    molecule_timeout_15 = (
        "${{ (github.base_ref == 'main' && github.head_ref == 'develop' && "
        "github.event.pull_request.head.repo.full_name == github.repository) && 60 || 15 }}"
    )
    hosted_timeout = " ".join(jobs["molecule-hosted"]["with"]["pull_request_timeout_minutes"].split())
    assert hosted_timeout == molecule_timeout_15
    hermes_timeout = " ".join(jobs["molecule-hermes-ui"]["with"]["pull_request_timeout_minutes"].split())
    assert hermes_timeout == molecule_timeout_15.replace("|| 15", "|| 25")
    for name in ("molecule-hosted", "molecule-hermes-ui"):
        timeout = " ".join(jobs[name]["with"]["pull_request_discover_timeout_minutes"].split())
        assert timeout == molecule_timeout_15
    nested = yaml.safe_load((WORKFLOWS / "_data-contract.yml").read_text())["jobs"]["llm-router-contract"]
    assert nested["with"]["timeout_minutes"] == "${{ inputs.timeout_minutes }}"


@pytest.mark.parametrize(("workflow", "job"), [
    ("_data-contract.yml", "syntax-check"),
    ("_data-contract.yml", "verify-inventory-load"),
])
def test_ansible_install_uses_cached_pinned_ci_requirements(workflow: str, job: str) -> None:
    steps = _job_steps(workflow, job)
    setup = next(step for step in steps if step.get("uses", "").startswith("actions/setup-python@"))
    assert setup["with"]["cache"] == "pip"
    assert setup["with"]["cache-dependency-path"] == ".github/requirements-ci.txt"
    galaxy_cache = next(step for step in steps if step.get("id") == "galaxy-cache")
    assert "hashFiles('requirements.yml')" in galaxy_cache["with"]["key"]
    galaxy_install = next(step for step in steps if step.get("uses", "").startswith("nick-fields/retry@"))
    assert galaxy_install["if"] == "steps.galaxy-cache.outputs.cache-hit != 'true'"
    assert galaxy_install["with"]["command"] == "ansible-galaxy install --force -r requirements.yml"
    install = next(step for step in steps if "pip install" in step.get("run", ""))
    assert "pip install -r .github/requirements-ci.txt" in install["run"]


@pytest.mark.parametrize(("workflow", "job"), [
    ("_data-contract.yml", "syntax-check"),
    ("_data-contract.yml", "verify-inventory-load"),
])
def test_galaxy_install_skips_exact_cache_hits(workflow: str, job: str) -> None:
    steps = _job_steps(workflow, job)
    cache = next(step for step in steps if step.get("id") == "galaxy-cache")
    install = next(step for step in steps if "ansible-galaxy install --force -r requirements.yml"
                   == step.get("with", {}).get("command"))
    assert cache["uses"].startswith("actions/cache@")
    assert install["if"] == "steps.galaxy-cache.outputs.cache-hit != 'true'"


def test_molecule_callers_preserve_roles_and_galaxy_settings() -> None:
    jobs = yaml.safe_load(CI_GATE.read_text())["jobs"]
    for name in ("molecule-hosted", "molecule-hermes-ui"):
        inputs = jobs[name]["with"]
        assert inputs["molecule_roles_path"] == "roles"
        assert "galaxy_cache_prefix" not in inputs
        assert "galaxy_force_install" not in inputs
        assert inputs["galaxy_retry_attempts"] == 4
        assert inputs["galaxy_step_timeout_minutes"] == 10
        assert inputs["galaxy_refresh_contracts_v5"] == "never"
        assert inputs["docker_timeout_seconds"] == 180
        assert "doppler_enabled" not in inputs
        assert "DOPPLER_TOKEN" not in jobs[name].get("secrets", {})


@pytest.mark.parametrize("job", [
    "router-contract-dependencies", "llm-router-contract", "llm-router-registry-contract",
])
def test_router_jobs_share_the_cached_dependency_action(job: str) -> None:
    steps = yaml.safe_load((WORKFLOWS / "_llm-router-contract.yml").read_text())["jobs"][job]["steps"]
    assert any(step.get("uses") == "./.github/actions/router-deps" for step in steps)


def test_exact_galaxy_cache_hits_do_not_force_reinstall_pinned_requirements() -> None:
    action_files = (
        WORKFLOWS.parent / "actions/router-deps/action.yml",
        WORKFLOWS.parent / "actions/inventory-load-contract/action.yml",
    )
    for path in action_files:
        steps = yaml.safe_load(path.read_text())["runs"]["steps"]
        assert not any(step.get("uses") == "./.github/actions/refresh-contracts" for step in steps)
        install = next(step for step in steps if step.get("uses", "").startswith("nick-fields/retry@"))
        assert install["if"].endswith("outputs.cache-hit != 'true'")

    workflow = yaml.safe_load((WORKFLOWS / "_data-contract.yml").read_text())
    syntax_steps = workflow["jobs"]["syntax-check"]["steps"]
    assert not any(step.get("uses") == "./.github/actions/refresh-contracts" for step in syntax_steps)
    install = next(step for step in syntax_steps if step.get("uses", "").startswith("nick-fields/retry@"))
    assert install["if"] == "steps.galaxy-cache.outputs.cache-hit != 'true'"


def test_hermes_memory_dependency_families_share_manual_compatibility_group() -> None:
    config = json.loads((WORKFLOWS.parents[1] / "renovate.json").read_text())
    rules = config["packageRules"]
    group = "Hermes memory plugin compatibility"

    assert config["vulnerabilityAlerts"]["automerge"] is False

    hermes_rule = next(
        rule for rule in rules
        if "NousResearch/hermes-agent" in rule.get("matchPackageNames", [])
    )
    plugin_rule = next(
        rule for rule in rules
        if "vectorize-io/hindsight" in rule.get("matchPackageNames", [])
        and rule.get("matchDatasources") == ["github-tags"]
    )
    sdk_rule = next(
        rule for rule in rules
        if rule.get("matchDepNames") == ["hindsight-client", "hindsight-embed"]
        and rule.get("allowedVersions") == "<1.0.0"
    )
    image_rule = next(
        rule for rule in rules
        if "ghcr.io/vectorize-io/hindsight" in rule.get("matchPackageNames", [])
        and rule.get("matchDatasources") == ["docker"]
    )

    for rule in (hermes_rule, plugin_rule, sdk_rule, image_rule):
        assert rule["groupName"] == group
        assert rule["automerge"] is False
        assert "dep:review" in rule["addLabels"]

    assert image_rule["pinDigests"] is True
    assert image_rule["minimumReleaseAge"] == "0 days"
    assert "matchManagers" not in image_rule

    assert "ordinary Hindsight client updates" in sdk_rule["description"]
    assert "review vulnerability fixes manually" in sdk_rule["description"]
    assert "ordinary SDK major proposals" in next(
        rule["description"] for rule in rules
        if rule.get("matchDepNames") == ["hindsight-client", "hindsight-embed"]
        and rule.get("matchUpdateTypes") == ["major"]
    )
    assert [rule for rule in rules if rule.get("minimumReleaseAge") == "0 days"] == [image_rule]


def test_router_dependency_action_caches_pinned_requirements() -> None:
    steps = yaml.safe_load((WORKFLOWS.parent / "actions/router-deps/action.yml").read_text())["runs"]["steps"]
    setup = next(step for step in steps if step.get("uses", "").startswith("actions/setup-python@"))
    assert setup["with"]["cache"] == "pip"
    assert setup["with"]["cache-dependency-path"] == ".github/requirements-ci.txt"
    key = next(step for step in steps if step.get("id") == "key")
    assert key["env"]["HASH"] == "${{ hashFiles('.github/requirements-ci.txt', 'requirements.yml') }}"
    restore = next(step for step in steps if step.get("id") == "router-deps-cache")
    assert restore["with"]["key"] == "${{ steps.key.outputs.key }}"
    install = next(step for step in steps if step.get("uses", "").startswith("nick-fields/retry@"))
    assert install["if"] == "steps.router-deps-cache.outputs.cache-hit != 'true'"


def test_self_checks_save_dependency_cache_only_without_router_dependency_job() -> None:
    workflow = yaml.safe_load((WORKFLOWS / "_data-contract.yml").read_text())
    steps = workflow["jobs"]["role-self-checks"]["steps"]
    action = next(step for step in steps if step.get("uses") == "./.github/actions/router-deps")
    assert action["with"]["save"] == (
        "${{ inputs.llm_router_playbooks == '[]' && "
        "!contains(inputs.pytest_targets, '\"tests/\"') && "
        "!contains(inputs.pytest_targets, '\"tests/llm_router/') }}"
    )
    router_dependencies = yaml.safe_load((WORKFLOWS / "_llm-router-contract.yml").read_text())[
        "jobs"]["router-contract-dependencies"]
    assert router_dependencies["if"] == "inputs.playbooks != '[]' || inputs.run_registry"


def test_ci_requirements_pin_exact_versions() -> None:
    lines = [line.strip() for line in (WORKFLOWS.parents[0] / "requirements-ci.txt").read_text().splitlines()
             if line.strip() and not line.lstrip().startswith("#")]
    assert any(line.startswith("ansible==") for line in lines)
    assert all("==" in line for line in lines)
