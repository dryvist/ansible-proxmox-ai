"""The inventory loader refuses an evaluation guest that also carries a production or secret-reading tag.

The guard is the loader's own assert task. Ansible's Templar renders its condition against offline container
fixtures, one per forbidden combination, so a change to the forbidden list or the suffix rule fails here.
"""

from __future__ import annotations

import re

import pytest
from jinja2.nativetypes import NativeEnvironment

from _eval_support import ROOT, load_yaml, render

LOADER = load_yaml(ROOT / "inventory/load_tofu/add_lxc_hosts.yml")
GUARD_FILE = "refuse_eval_tag_conflicts.yml"
GUARD_NAME = "Refuse an evaluation guest that also carries a production or secret-reading tag"
GUARD = next(task for task in load_yaml(ROOT / "inventory/load_tofu" / GUARD_FILE) if task.get("name") == GUARD_NAME)
BASE_FORBIDDEN = {
    "managed-secrets", "clickhouse", "ai-proxied", "dify", "langflow", "next-ai-drawio",
    "sim", "llm-gpu-classify", "hermes-agent",
}
ROSTER_FIXTURE = {
    "donna": {"container": "fixture-donna"},
    "example-new": {"container": "fixture-new"},
    "hermes-private": {"container": "fixture-private"},
    "router-only": {"owns": []},
}


def forbidden_tags(roster: dict = ROSTER_FIXTURE) -> list[str]:
    env = NativeEnvironment()
    env.filters.update(
        dict2items=lambda values: [{"key": key, "value": value} for key, value in values.items()],
        regex_replace=lambda value, pattern, replacement="": re.sub(pattern, replacement, str(value)),
    )
    return env.from_string(GUARD["vars"]["_eval_guard_forbidden_tags"]).render(
        tofu_data={"agents": roster}
    )


FORBIDDEN = set(forbidden_tags())
EVAL_TAGS = ["sim-eval", "future-eval"]


def passes(tags: list[str], roster: dict = ROSTER_FIXTURE) -> bool:
    """True when the loader accepts a container carrying these tags, using the guard's own variables."""
    variables = {
        "item": {"key": "fixture-container", "value": {"tags": tags}},
        "tofu_data": {"agents": roster},
        "_eval_guard_forbidden_tags": forbidden_tags(roster),
    }
    return all(render("{{ " + condition + " }}", variables) for condition in GUARD["ansible.builtin.assert"]["that"])


def test_the_guard_runs_before_any_host_is_added() -> None:
    imports = [task.get("ansible.builtin.import_tasks") for task in LOADER]
    first_add_host = next(i for i, task in enumerate(LOADER) if "ansible.builtin.add_host" in task or (
        task.get("ansible.builtin.import_tasks") == "add_lxc_host_inventory.yml"))

    assert imports.index(GUARD_FILE) < first_add_host


def test_the_guard_checks_every_published_container_and_only_when_some_are_published() -> None:
    assert GUARD["loop"] == "{{ tofu_data.containers | dict2items }}"
    assert GUARD["when"] == ["tofu_data.containers is defined", "tofu_data.containers | length > 0"]


def test_the_forbidden_list_is_the_production_and_secret_reading_set() -> None:
    assert BASE_FORBIDDEN <= FORBIDDEN
    assert FORBIDDEN - BASE_FORBIDDEN == {"hermes-donna", "hermes-example-new", "hermes-private"}
    assert "hermes-router-only" not in forbidden_tags()


@pytest.mark.parametrize("forbidden", sorted(FORBIDDEN))
@pytest.mark.parametrize("eval_tag", EVAL_TAGS)
def test_an_evaluation_tag_with_a_forbidden_tag_is_refused(eval_tag: str, forbidden: str) -> None:
    assert passes([eval_tag, forbidden]) is False


@pytest.mark.parametrize("forbidden", sorted(FORBIDDEN))
@pytest.mark.parametrize("eval_tag", EVAL_TAGS)
def test_the_refusal_does_not_depend_on_tag_order(eval_tag: str, forbidden: str) -> None:
    assert passes([forbidden, eval_tag]) is False


@pytest.mark.parametrize("forbidden", sorted(FORBIDDEN))
def test_a_forbidden_tag_is_refused_alongside_other_tags(forbidden: str) -> None:
    assert passes(["sim-eval", "ollama", forbidden]) is False


@pytest.mark.parametrize(
    "tags",
    [
        pytest.param([], id="no-tags"),
        pytest.param(["dify"], id="dify-production"),
        pytest.param(["langflow"], id="langflow-production"),
        pytest.param(["sim"], id="sim-production"),
        pytest.param(["managed-secrets"], id="managed-secrets-production"),
        pytest.param(["clickhouse"], id="clickhouse-production"),
        pytest.param(["ai-proxied"], id="ai-proxied-production"),
        pytest.param(["sim-eval"], id="sim-eval-alone"),
        pytest.param(["future-eval"], id="future-eval-alone"),
        pytest.param(["sim-eval", "future-eval"], id="two-eval-tags"),
        pytest.param(["sim-eval", "ollama"], id="eval-with-unrelated-tag"),
    ],
)
def test_allowed_tag_sets_are_accepted(tags: list[str]) -> None:
    assert passes(tags) is True
