"""The per-agent capability table: shared code reads it instead of agent names."""
import re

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
        'hermes-private', 'pepper'}
    for path in ['playbooks/agents.yml', 'playbooks/recover-hermes-queue.yml']:
        assert 'codex_runner' not in (ROOT / path).read_text()
