"""The per-agent capability table: shared code reads it instead of agent names."""
import json
import re

import pytest
import yaml
from ansible.module_utils.parsing.convert_bool import boolean
from jinja2 import Environment, StrictUndefined

from _pepper_identity_shared import ROOT, ROLE
from _role_files import role_defaults

TABLE_FILE = ROLE / 'defaults/main/00-agent-capabilities.yml'


def test_every_capability_used_in_the_table_is_documented():
    documented = set(re.findall(r'^#   (\w+):', TABLE_FILE.read_text(), re.M))
    table = role_defaults(ROLE)['hermes_agent_capabilities_by_identity']
    assert {key for caps in table.values() for key in caps} <= documented


def test_both_profile_loaders_exclude_pepper():
    for path in ['roles/hermes_agent/tasks/main.yml', 'playbooks/tasks/load_hermes_profiles.yml']:
        assert '.operational_profiles | default(true) | bool' in (ROOT / path).read_text()
    table = role_defaults(ROLE)['hermes_agent_capabilities_by_identity']
    assert {name for name, caps in table.items() if caps.get('operational_profiles') is False} == {
        'donna', 'hermes-private', 'jarvis', 'pepper'}
    for path in ['playbooks/agents.yml', 'playbooks/recover-hermes-queue.yml']:
        assert 'codex_runner' not in (ROOT / path).read_text()


@pytest.mark.parametrize(('identity', 'isolated', 'profiles_emptied'), [
    ('pepper', True, True),
    ('hermes-private', False, True),
    ('donna', False, True),
    ('jarvis', False, True),
    ('hermes', False, False),
])
def test_operational_profiles_rule_empties_the_profile_list(identity, isolated, profiles_emptied):
    table = role_defaults(ROLE)['hermes_agent_capabilities_by_identity']
    main = yaml.safe_load((ROLE / 'tasks/main.yml').read_text())
    guard = next(task for task in main if task.get('name') == 'Keep operational profiles off the private identity')
    env = Environment(undefined=StrictUndefined)
    env.filters['bool'] = boolean
    rule = env.compile_expression(guard['when'])
    assert rule(hermes_agent_capabilities=table.get(identity, {}), hermes_agent_isolated=isolated) is profiles_emptied


def test_jarvis_gets_his_board_his_digest_duties_and_skill_approval():
    defaults = role_defaults(ROLE)
    env = Environment(undefined=StrictUndefined)
    env.filters.update(bool=boolean, to_json=json.dumps)

    def render(name_or_text, identity):
        capabilities = defaults['hermes_agent_capabilities_by_identity'].get(identity, {})
        return env.from_string(name_or_text).render(
            {**defaults, 'hermes_agent_capabilities': capabilities, 'hermes_agent_a2a_peers': []})

    template = (ROLE / 'templates/config.yaml.j2').read_text()
    approval = next(line for line in template.splitlines() if line.startswith('  write_approval:'))
    tail = defaults['hermes_agent_direct_cron_jobs_digest'][0]['prompt_tail']
    assert all('jarvis' in job['identities'] for job in defaults['hermes_agent_direct_cron_jobs_digest'])
    for identity, has_them in (('jarvis', True), ('hermes', False)):
        assert ("'kanban'" in render(defaults['hermes_agent_slack_toolsets'], identity)) is has_them
        assert ('smart-home/christmas-lights' in render(tail, identity)) is has_them
        assert yaml.safe_load(render(approval, identity)) == {'write_approval': has_them}
