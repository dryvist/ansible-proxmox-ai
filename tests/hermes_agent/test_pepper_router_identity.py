"""Pepper router identity boundary regressions."""

from __future__ import annotations

import yaml
from jinja2 import StrictUndefined
from jinja2.nativetypes import NativeEnvironment

from _pepper_identity_shared import ROOT, ROLE
from _role_files import role_defaults, resolve_isolated


def test_pepper_router_policy_and_profile_exclusion():
    defaults = role_defaults(ROOT / 'roles/llm_router')
    targets = next(v for v in defaults.values() if isinstance(v, list) and any(
        isinstance(k, dict) and k.get('alias') == 'pepper' for k in v))
    key = next(k for k in targets if k.get('alias') == 'pepper')
    assert key['allowed_classes'] == ['local']
    assert key['tags'] == ['&zdr', '!free', '!retains', '&local']
    assert key['router_settings']['enable_tag_filtering'] is True
    assert key['object_permission'] == {'mcp_servers': [], 'mcp_access_groups': [], 'agents': []}
    assert 'zdr_only' not in key
    assert "not in (llm_router_agent_key_enabled" in defaults['_llm_router_hermes_profile_keys']
    core = yaml.safe_load((ROOT / 'inventory/group_vars/all/00-core.yml').read_text())
    assert 'pepper' in core['llm_router_agent_key_enabled']


def test_pepper_router_key_does_not_add_the_goal_judge_route():
    defaults = role_defaults(ROOT / 'roles/llm_router')
    key = next(k for k in defaults['_llm_router_target_virtual_keys'] if k.get('alias') == 'pepper')
    env = NativeEnvironment(undefined=StrictUndefined)
    env.filters['unique'] = lambda values: list(dict.fromkeys(values))
    models = env.from_string(key['models']).render(
        hermes_brain_model='fixture-brain', llm_router_d1_rungs_by_class={'local': ['fixture-local']},
        llm_router_studio_model_names=['fixture-studio'], hermes_goal_judge_model='fixture-judge')
    assert models == ['fixture-brain', 'fixture-local', 'fixture-studio']
    tasks = yaml.safe_load((ROLE / 'tasks/main.yml').read_text())
    environment = next(t['vars']['hermes_runtime_gateway_environment'] for t in tasks
                       if 'hermes_runtime_gateway_environment' in t.get('vars', {}))
    from ansible.plugins.filter.core import dict_to_list_of_dict_key_value_elements
    env.filters['dict2items'] = dict_to_list_of_dict_key_value_elements
    for identity, isolated in [('tracker-x', True), ('pepper', False), ('hermes', False),
                               ('hermes-private', False), ('donna', False), ('jarvis', False)]:
        entries = env.from_string(environment).render(resolve_isolated(dict(
            hermes_agent_id=identity, hermes_agent_isolated=isolated,
            hermes_agent_cron_goal_mode_jobs=['fixture-job'],
            hermes_agent_github_app_slug='fixture', hermes_agent_github_trust_boundary_default='fixture',
            hermes_agent_kanban_goal_max_turns=8, hermes_agent_proxy_environment={},
            hermes_agent_proxy_only=isolated)))
        jobs = next(entry['value'] for entry in entries if entry['name'] == 'HERMES_CRON_GOAL_JOBS')
        assert jobs == ('' if isolated else 'fixture-job')
