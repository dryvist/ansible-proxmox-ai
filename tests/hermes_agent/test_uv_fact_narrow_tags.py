"""The PM-managed uv fact exists under every --tags selection.

The `hermes_agent_uv_bin` default reads `hermes_runtime_uv_bin`, and the plugin import
passes `hermes_runtime_uv_bin` from `hermes_agent_uv_bin`. Only a fact breaks that cycle.
The runtime install publishes it under `hermes_runtime_install`; a run without that tag
(for example `--tags hermes_profiles_env`) needs an always-tagged task to publish `hermes_agent_uv_bin`.
"""
from pathlib import Path

import yaml

MAIN = Path(__file__).resolve().parents[2] / 'roles/hermes_agent/tasks/main.yml'


def test_an_always_task_after_the_install_publishes_the_uv_fact():
    tasks = yaml.safe_load(MAIN.read_text())
    install = next(i for i, t in enumerate(tasks)
                   if (t.get('ansible.builtin.import_role') or {}).get('tasks_from') == 'install')
    publishers = [t for t in tasks[install + 1:]
                  if 'hermes_agent_uv_bin' in (t.get('ansible.builtin.set_fact') or {})]
    assert publishers, 'no task after the runtime install publishes hermes_agent_uv_bin'
    assert all(t.get('tags') == 'always' for t in publishers), publishers
    assert all('hermes_runtime_pm_uv is not defined' in t['when'] for t in publishers), publishers
