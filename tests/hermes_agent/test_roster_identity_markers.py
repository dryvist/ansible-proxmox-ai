"""Hermes identity markers come from the agent roster, with no per-agent allowlist."""
import re

import yaml
from jinja2 import StrictUndefined
from jinja2.nativetypes import NativeEnvironment

from _pepper_identity_shared import ROOT


def test_roster_identity_mapping_and_conflicting_tag_rejection():
    tasks = yaml.safe_load((ROOT / 'inventory/load_tofu/add_lxc_host_inventory.yml').read_text())
    mapping = next(t['ansible.builtin.add_host']['hermes_agent_identity'] for t in tasks
                   if 'ansible.builtin.add_host' in t)
    guard = next(t for t in yaml.safe_load(
        (ROOT / 'inventory/load_tofu/assert_hermes_identity.yml').read_text())
                  if t['name'] == 'Reject conflicting or unrecognized Hermes identity markers')
    env = NativeEnvironment(undefined=StrictUndefined)
    env.filters.update(
        difference=lambda values, rejected: [value for value in values if value not in rejected],
        intersect=lambda values, candidates: [value for value in values if value in candidates],
        regex_replace=lambda value, pattern, replacement='': re.sub(pattern, replacement, str(value)),
    )
    env.tests['match'] = lambda value, pattern: re.match(pattern, str(value)) is not None
    roster_fixture = {
        'pepper': {'container': 'fixture-pepper'},
        'donna': {'container': 'fixture-donna'},
        'example-new': {'container': 'fixture-new'},
        'hermes-private': {'container': 'fixture-private'},
    }
    agent_by_container = {
        agent['container']: name for name, agent in roster_fixture.items()
        if 'container' in agent
    }

    def guard_passes(container, tags):
        context = dict(
            item={'key': container, 'value': {'tags': tags}},
            _ai_agent_by_container=agent_by_container,
        )
        for name, expression in guard.get('vars', {}).items():
            context[name] = env.from_string(expression).render(context)
        return all(bool(env.from_string('{{ ' + expression + ' }}').render(context))
                   for expression in guard['ansible.builtin.assert']['that'])

    for container, identity in agent_by_container.items():
        context = dict(item={'key': container, 'value': {'tags': []}},
                       _ai_agent_by_container=agent_by_container)
        assert env.from_string(mapping).render(context) == identity

    cases = [
        ('fixture-pepper', ['hermes-agent', 'hermes-pepper'], True),
        ('fixture-new', ['hermes-agent', 'hermes-example-new'], True),
        ('fixture-private', ['hermes-agent', 'hermes-private'], True),
        ('fixture-pepper', ['hermes-agent', 'hermes-pepper', 'hermes-donna'], False),
        ('fixture-pepper', ['hermes-pepper'], False),
        ('fixture-unknown', ['hermes-agent', 'hermes-unknown'], False),
    ]
    for container, markers, valid in cases:
        assert guard_passes(container, markers) is valid
