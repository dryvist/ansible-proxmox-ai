"""The cron doctor and the soul drill run only when their tag is asked for."""

from pathlib import Path

import yaml

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def _main_tasks():
    return yaml.safe_load((ROLE / "tasks" / "main.yml").read_text())


def _import(name):
    return next(t for t in _main_tasks() if t.get("ansible.builtin.import_tasks") == name)


def test_both_are_opt_in():
    doctor = _import("cron_doctor.yml")
    drill = _import("soul_drill.yml")
    assert doctor["tags"] == ["never", "hermes_cron_doctor"]
    assert drill["tags"] == ["never", "hermes_soul_drill"]
    assert doctor["when"] == "'hermes_cron_doctor' in ansible_run_tags"
    assert drill["when"] == "'hermes_soul_drill' in ansible_run_tags"


def test_cron_doctor_writes_nothing_and_fails_on_issue():
    tasks = yaml.safe_load((ROLE / "tasks" / "cron_doctor.yml").read_text())
    commands = [t for t in tasks if "ansible.builtin.command" in t]
    assert commands and all(t["changed_when"] is False for t in commands)
    assert commands[0]["ansible.builtin.command"].endswith("cron doctor")
    assert any(t.get("ansible.builtin.assert", {}).get("that") == "_hermes_agent_cron_doctor.rc == 0" for t in tasks)


def test_soul_drill_never_touches_the_pinned_record():
    text = (ROLE / "tasks" / "soul_drill.yml").read_text()
    tasks = yaml.safe_load(text)
    writes = [t for t in tasks if "ansible.builtin.lineinfile" in t]
    assert len(writes) == 1
    assert writes[0]["ansible.builtin.lineinfile"]["path"].endswith("/SOUL.md")
    defaults = yaml.safe_load((ROLE / "defaults" / "main" / "46-soul-drill.yml").read_text())
    assert defaults["hermes_agent_soul_drill_line"].startswith("<!--")
