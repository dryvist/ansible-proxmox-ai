"""Static contract for the fleet board's first administrator and agent registration."""

from _collection_paths import hermes_role_root

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE = hermes_role_root("hermes_ui_docker")
DEFAULTS = ROLE / "defaults" / "main.yml"
MAIN = ROLE / "tasks" / "main.yml"
ADMIN = ROLE / "tasks" / "paperclip_admin.yml"
AGENTS = ROLE / "tasks" / "paperclip_agents.yml"
COMPOSE = ROLE / "templates" / "docker-compose.yml.j2"
EXPECTED = [
    ("vikunja-clerk", "Vikunja Clerk"),
    ("vikunja-triage", "Vikunja Triage"),
    ("vikunja-nightly", "Vikunja Nightly"),
    ("vikunja-windows", "Vikunja Windows"),
    ("youtrack-clerk", "YouTrack Clerk"),
    ("zammad-clerk", "Zammad Clerk"),
]
SECRET_WORDS = ("password", "cookie", "apiKey", "pcp_bootstrap", "bootstrap_argv")


def _flat(tasks):
    for task in tasks or []:
        if "block" in task:
            yield from _flat(task["block"])
        else:
            yield task


def _tasks(path):
    return list(_flat(yaml.safe_load(path.read_text(encoding="utf-8"))))


def test_six_agents_are_declared_once_with_three_fields():
    agents = yaml.safe_load(DEFAULTS.read_text(encoding="utf-8"))["hermes_ui_docker_paperclip_agents"]
    assert [(a["name"], a["title"]) for a in agents] == EXPECTED
    assert all(set(a) == {"name", "profile_path", "title"} for a in agents)
    assert [a["profile_path"] for a in agents] == [f"/p/{name}" for name, _ in EXPECTED]
