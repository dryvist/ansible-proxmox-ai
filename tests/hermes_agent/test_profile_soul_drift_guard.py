"""A dashboard edit of a profile SOUL.md survives a converge; a pack update still lands."""
from __future__ import annotations

import hashlib
from pathlib import Path

import pytest
import yaml
from jinja2 import Environment

from _role_files import role_defaults

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
ENV = Environment()
ENV.filters["bool"] = lambda v: v if isinstance(v, bool) else str(v).strip().lower() in {"1", "true", "yes", "on"}
ENV.filters["hash"] = lambda v, algo: hashlib.new(algo, v.encode()).hexdigest()


def _tasks() -> list[dict]:
    return yaml.safe_load((ROLE / "tasks" / "profiles.yml").read_text())


def _task(prefix: str) -> dict:
    return next(t for t in _tasks() if str(t.get("name", "")).startswith(prefix))


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def _keep(live: str | None, pinned: str | None, render: str, overwrite: bool = False) -> bool:
    task = _task("Decide whether to keep a hand-edited SOUL.md")
    stat = lambda text: {"exists": text is not None, "checksum": _sha(text) if text is not None else None}
    ctx = {
        "hermes_agent_soul_overwrite": overwrite,
        "_hermes_agent_soul_render": render,
        "_live": stat(live),
        "_pinned": stat(pinned),
    }
    out = ENV.from_string(task["ansible.builtin.set_fact"]["_hermes_agent_soul_keep"].strip()).render(**ctx)
    return out.strip() == "True"


@pytest.mark.parametrize(
    ("live", "pinned", "render", "overwrite", "keep"),
    [
        ("edited", "v1", "v1", False, True),  # dashboard edit, same pin: keep
        ("edited", "v1", "v2", False, True),  # dashboard edit, new pin: keep and diff
        ("edited", "v1", "v2", True, False),  # overwrite flag: write the pin
        ("v1", "v1", "v2", False, False),  # unedited file: the pack update lands
        ("v2", "v1", "v2", False, False),  # already equal to the render: no drift
        ("old", None, "v2", False, False),  # first converge with the guard: write as before
        (None, "v1", "v2", False, False),  # missing file: write it
    ],
)
def test_keep_rule(live, pinned, render, overwrite, keep) -> None:
    assert _keep(live, pinned, render, overwrite) is keep


def test_writer_skips_a_kept_file_and_the_pin_record_always_follows_the_render() -> None:
    deploy = _task("Deploy composed SOUL.md")
    assert "not (_hermes_agent_soul_keep | bool)" in deploy["when"]
    assert deploy["ansible.builtin.copy"]["content"] == "{{ _hermes_agent_soul_render }}"
    record = _task("Record the pinned SOUL.md render")
    assert record["ansible.builtin.copy"]["content"] == "{{ _hermes_agent_soul_render }}"
    assert record["ansible.builtin.copy"]["dest"].endswith("/.SOUL.md.pinned")
    names = [t.get("name", "") for t in _tasks()]
    assert names.index(next(n for n in names if n.startswith("Deploy composed SOUL.md"))) < names.index(
        next(n for n in names if n.startswith("Record the pinned SOUL.md"))
    )


def test_a_kept_edit_prints_its_diff_and_overwrite_defaults_off() -> None:
    assert role_defaults(ROLE)["hermes_agent_soul_overwrite"] is False
    diff = _task("Diff the hand-edited SOUL.md")
    assert "ansible.utils.fact_diff" in diff
    report = _task("Report the kept SOUL.md edit")
    assert "_hermes_agent_soul_diff.diff_lines" in report["ansible.builtin.debug"]["msg"]
