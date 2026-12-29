"""Pepper router identity boundary regressions."""

from __future__ import annotations

import yaml

from _registry import REPO_ROOT as ROOT
from _role_files import role_defaults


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
