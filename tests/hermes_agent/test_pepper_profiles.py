"""Exercise the production fail-closed profile guard on local fixture homes."""
import os
from pathlib import Path
import subprocess
import sys

import pytest
import yaml

ROLE = Path(__file__).resolve().parents[2] / 'roles/hermes_agent'


def _run_guard(tmp_path, identity, isolated, state, tags):
    profiles = tmp_path / 'home/profiles'
    profiles.parent.mkdir()
    if state != 'missing':
        profiles.mkdir()
    if state in ['inherited', 'hidden']:
        (profiles / ('.restored' if state == 'hidden' else 'restored')).mkdir()
    if state == 'symlink':
        (profiles / 'restored').symlink_to(tmp_path / 'missing-profile')
    if state == 'root-link':
        profiles.rmdir()
        profiles.symlink_to(tmp_path / 'restored')
        (tmp_path / 'restored').mkdir()
    entry = next(t for t in yaml.safe_load((ROLE / 'tasks/main.yml').read_text())
                 if t.get('ansible.builtin.import_tasks') == 'pepper_profiles.yml')
    entry['ansible.builtin.import_tasks'] = str(ROLE / 'tasks/pepper_profiles.yml')
    playbook = tmp_path / 'verify.yml'
    playbook.write_text(yaml.safe_dump([dict(
        name='Verify inherited profile isolation', hosts='localhost', gather_facts=False,
        vars=dict(hermes_agent_identity=identity, hermes_agent_isolated=isolated,
                  hermes_agent_hermes_home=str(profiles.parent),
                  ansible_python_interpreter=sys.executable),
        tasks=[entry])]))
    result = subprocess.run(
        ['ansible-playbook', str(playbook), '-i', 'localhost,', '-c', 'local', '--tags', tags],
        env=dict(os.environ, ANSIBLE_LOCAL_TEMP=str(tmp_path / 'local'),
                 ANSIBLE_REMOTE_TEMP=str(tmp_path / 'remote'),
                 ANSIBLE_OPENTELEMETRY_ENABLED='true',
                 ANSIBLE_OPENTELEMETRY_STORE_SPANS_IN_FILE='/dev/null'),
        text=True, capture_output=True, check=False)
    return result, profiles


@pytest.mark.parametrize(('identity', 'isolated'), [
    ('pepper', True), ('hermes', False), ('hermes-private', False), ('donna', False), ('jarvis', False),
])
@pytest.mark.parametrize('state', ['missing', 'empty', 'inherited', 'hidden', 'symlink', 'root-link'])
def test_inherited_profile_homes_fail_only_for_isolated_posture(tmp_path, identity, isolated, state):
    result, profiles = _run_guard(tmp_path, identity, isolated, state, 'hermes_profiles_env')
    rejects = isolated and state not in ['missing', 'empty']
    assert result.returncode == (2 if rejects else 0), result.stdout + result.stderr
    assert '[WARNING]' not in result.stdout + result.stderr
    assert profiles.exists() == (state != 'missing')


@pytest.mark.parametrize('state', ['empty', 'inherited', 'hidden', 'symlink'])
def test_opt_in_archive_moves_inherited_homes_out_of_profiles(tmp_path, state):
    result, profiles = _run_guard(tmp_path, 'pepper', True, state,
                                  'hermes_profiles_env,hermes_pepper_profile_archive')
    assert result.returncode == 0, result.stdout + result.stderr
    assert '[WARNING]' not in result.stdout + result.stderr
    assert not list(profiles.iterdir())
    archive = profiles.parent / 'profile-archive'
    archived = [entry.name for run in archive.iterdir() for entry in run.iterdir()] if archive.exists() else []
    assert archived == ([] if state == 'empty' else ['.restored' if state == 'hidden' else 'restored'])
