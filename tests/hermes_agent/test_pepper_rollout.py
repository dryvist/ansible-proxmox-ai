"""Pepper secret domains use the shared roster paths."""
from pathlib import Path
import os
import subprocess

import pytest
import yaml
from jinja2 import StrictUndefined
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize('identities', [[], ['hermes'], ['hermes-private'], ['donna'],
                                        ['hermes', 'donna'], ['pepper'], ['hermes', 'pepper']])
@pytest.mark.parametrize('run_tags,skip_tags', [
    (['all'], []), (['llm_router'], []),
    (['hermes_agent'], []), (['llm'], []),
    (['agent'], []), (['ai'], []),
    (['hermes_profiles_env'], []), (['hermes_patches'], []),
    (['hermes_crons'], []), (['hermes_runtime_install'], []),
    (['hermes_units_gateways'], []), (['hermes_agent_logging'], []),
    (['hermes_content_scripts'], []),
    (['hermes_delivery_probe'], []), (['tagged'], []),
    (['squid'], []), (['squid'], ['squid']), (['squid'], ['hermes_agent']),
    (['untagged'], []), (['always'], []),
    (['all'], ['hermes_agent']), (['hermes_agent'], ['ai']),
    (['hermes_profiles_env'], ['hermes_profiles_env']),
    (['llm_router', 'hermes_profiles_env'], []),
    (['all'], ['all']), (['all'], ['tagged']),
    (['all'], ['hermes_crons']),
    (['all'], ['hermes_runtime_install', 'hermes_content_scripts', 'hermes_profiles_env',
               'hermes_patches', 'hermes_crons', 'hermes_units_gateways',
               'hermes_agent_logging', 'hermes_delivery_probe']),
])
def test_pepper_domain_uses_shared_roster_paths_independent_of_runtime_tags(identities, run_tags, skip_tags):
    directory = ROOT / 'inventory/group_vars/all/openbao_secrets'
    identity_domains = yaml.safe_load((directory / '10-domains-identities.yml').read_text())
    fleet = yaml.safe_load((directory / '10-domains.yml').read_text())
    roster = yaml.safe_load((directory / '11-roster-domains.yml').read_text())
    static = (fleet['_openbao_secrets_static_domains_fleet']
              + identity_domains['_openbao_secrets_static_domains_identities'])
    # The roster includes Pepper regardless of the selected host and tag set.
    context = dict(_openbao_secrets_static_domains=static,
                   ai_agents={'pepper': {'container': 'fixture'}},
                   ai_agent_owner={}, ai_callers={}, openbao_app_agent_tier_reader_domains=[],
                   ansible_play_hosts_all=identities, ansible_run_tags=run_tags, ansible_skip_tags=skip_tags,
                   hostvars={identity: {'hermes_agent_identity': identity} for identity in identities})
    env = NativeEnvironment(undefined=StrictUndefined)
    env.filters.update(intersect=lambda a, b: list(set(a) & set(b)),
                       difference=lambda a, b: list(set(a) - set(b)), bool=bool)
    domains = env.from_string(roster['openbao_secrets_domains']).render(context)
    pepper = [d for d in domains if d['name'] == 'pepper']
    expected_paths = [
        {'path': 'ai/pepper', 'optional': True},
        'apps/pepper',
        {'path': 'apps/pepper-gw', 'optional': True},
    ]
    assert pepper == [{'name': 'pepper', 'paths': expected_paths, 'required': True}]
    assert [d for d in domains if d['name'] in {s['name'] for s in static}] == static
    assert {'path': 'ai/pepper', 'optional': True} in pepper[0]['paths']
    play = yaml.safe_load((ROOT / 'playbooks/agents.yml').read_text())[0]
    runtime = next(task for task in play['tasks'][0]['block'] if task['name'] == 'Include hermes_agent role')
    assert 'when' not in runtime



def test_openbao_scope_tags_are_runtime_tags_without_identity_gates():
    roster_path = ROOT / 'inventory/group_vars/all/openbao_secrets/11-roster-domains.yml'
    roster_text = roster_path.read_text()
    roster = yaml.safe_load(roster_text)
    agents = yaml.safe_load((ROOT / 'playbooks/agents.yml').read_text())
    component_tags = set(agents[0]['tags'])
    for task in yaml.safe_load((ROOT / 'roles/hermes_agent/tasks/main.yml').read_text()):
        tags = task.get('tags', [])
        if isinstance(tags, str):
            tags = [tags]
        component_tags.update(tag for tag in tags if tag.startswith('hermes_'))
    assert set(roster['openbao_secrets_hermes_tag_domains']) <= component_tags
    assert 'hermes_agent_pepper_play_tags' not in roster_text
    assert 'hermes_agent_pepper_runtime_selected' not in roster_text
    runtime = next(task for task in agents[0]['tasks'][0]['block']
                   if task['name'] == 'Include hermes_agent role')
    assert 'when' not in runtime


@pytest.mark.parametrize('identity', ['pepper', 'hermes', 'hermes-private', 'donna'])
@pytest.mark.parametrize('tags,skip,selected', [
    ('llm_router', '', False), ('hermes_profiles_env', '', True), ('squid', '', False),
    ('all', 'hermes_agent', False), ('all', '', True),
])
def test_cli_tag_selection_runs_the_role_for_every_identity(tmp_path, identity, tags, skip, selected):
    play = yaml.safe_load((ROOT / 'playbooks/agents.yml').read_text())[0]
    runtime = next(task for task in play['tasks'][0]['block'] if task['name'] == 'Include hermes_agent role')
    assert 'when' not in runtime
    role_tasks = yaml.safe_load((ROOT / 'roles/hermes_agent/tasks/main.yml').read_text())
    runtime_tags = set(play['tags'])
    for task in role_tasks:
        task_tags = task.get('tags', [])
        task_tags = [task_tags] if isinstance(task_tags, str) else task_tags
        runtime_tags.update(tag for tag in task_tags if tag not in {'always', 'never'})
    fixture = tmp_path / 'verify.yml'
    fixture.write_text(yaml.safe_dump([dict(
        name='Verify Hermes runtime tag selection', hosts='localhost', gather_facts=False,
        tags=play['tags'], vars=dict(hermes_agent_identity=identity),
        tasks=[dict(name='Require fixture runtime provisioning', tags=sorted(runtime_tags),
                    **{'ansible.builtin.assert': {'that': ['false']}})])]))
    result = subprocess.run(
        ['ansible-playbook', str(fixture), '-i', 'localhost,', '-c', 'local',
         '--tags', tags, '--skip-tags', skip],
        env=dict(os.environ, ANSIBLE_LOCAL_TEMP=str(tmp_path / 'local'),
                 ANSIBLE_OPENTELEMETRY_ENABLED='true',
                 ANSIBLE_OPENTELEMETRY_STORE_SPANS_IN_FILE='/dev/null'),
        text=True, capture_output=True, check=False)
    assert result.returncode == (2 if selected else 0), result.stdout + result.stderr
    assert '[WARNING]' not in result.stdout + result.stderr
