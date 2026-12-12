"""The uv path resolves under every --tags selection.

`hermes_agent_uv_bin` defaults to `hermes_runtime_uv_bin`. A collection import that passed
`hermes_runtime_uv_bin` back from `hermes_agent_uv_bin` would close a cycle that only the
runtime install's fact breaks, so a run without `hermes_runtime_install` (for example
`--tags hermes_profiles_env`) would fail with a recursive template. The imports leave
`hermes_runtime_uv_bin` to the install's fact or the collection's fallback.
"""

from _collection_paths import hermes_role_root
from pathlib import Path

import yaml

ROLE = hermes_role_root("hermes_agent")


def test_no_task_passes_the_runtime_uv_back_from_the_agent_uv():
    default = yaml.safe_load((ROLE / 'defaults/main/00-identity.yml').read_text())['hermes_agent_uv_bin']
    assert 'hermes_runtime_uv_bin' in default
    cyclic = [(path.name, task['name'])
              for path in sorted((ROLE / 'tasks').glob('*.yml'))
              for task in yaml.safe_load(path.read_text()) or []
              if 'hermes_agent_uv_bin' in str((task.get('vars') or {}).get('hermes_runtime_uv_bin', ''))]
    assert not cyclic, cyclic
