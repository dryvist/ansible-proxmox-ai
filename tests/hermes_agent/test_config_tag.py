from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def test_config_step_has_its_own_tag():
    tasks = yaml.safe_load((ROOT / "roles/hermes_agent/tasks/main.yml").read_text())
    step = next(t for t in tasks if t.get("ansible.builtin.import_tasks") == "config_and_content.yml")
    assert {"hermes_profiles_env", "hermes_config"} <= set(step["tags"])


def test_config_tag_loads_the_catalogs_it_reads():
    plays = yaml.safe_load((ROOT / "playbooks/agents.yml").read_text())
    pre = [t for p in plays for t in p.get("pre_tasks", [])]
    for loader in ("tasks/load_model_catalog.yml", "tasks/load_fabric_registry.yml"):
        task = next(t for t in pre if t.get("ansible.builtin.import_tasks") == loader)
        assert "hermes_config" in task["tags"], loader
