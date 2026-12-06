"""The Hermes service user exists before the shared runtime install hands it files."""
from pathlib import Path

import yaml

TASKS = Path(__file__).resolve().parents[2] / 'roles/hermes_agent/tasks'


def _load(name):
    return yaml.safe_load((TASKS / name).read_text())


def test_runtime_user_is_created_before_the_runtime_install():
    main = _load('main.yml')
    prerequisites = next(i for i, task in enumerate(main)
                         if task.get('ansible.builtin.import_tasks') == 'install_prerequisites.yml')
    runtime = next(i for i, task in enumerate(main)
                   if (task.get('ansible.builtin.import_role') or {}).get('name') == 'dryvist.ai_agents.hermes_runtime'
                   and task['ansible.builtin.import_role'].get('tasks_from') == 'install')
    assert prerequisites < runtime
    users = [task for task in _load('install_prerequisites.yml') if 'ansible.builtin.user' in task]
    assert [task['ansible.builtin.user']['name'] for task in users] == ['{{ hermes_agent_user }}']
