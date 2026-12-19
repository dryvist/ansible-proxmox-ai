"""A Hermes guest on the proxied-egress firewall profile runs its gateway through the proxy."""
from pathlib import Path

import yaml
from jinja2 import Environment

ROOT = Path(__file__).resolve().parents[2]
DEFAULTS = yaml.safe_load((ROOT / 'roles/hermes_agent/defaults/main/167-isolated-egress.yml').read_text())


def _proxy_only(**context):
    env = Environment()
    env.filters['bool'] = lambda value: value is True or str(value).lower() in ('true', 'yes', '1')
    env.filters['intersect'] = lambda left, right: [item for item in left if item in right]
    context.setdefault('hermes_agent_proxy_only_tags', DEFAULTS['hermes_agent_proxy_only_tags'])
    context.setdefault('hermes_agent_direct_egress_tag', DEFAULTS['hermes_agent_direct_egress_tag'])
    return env.from_string(DEFAULTS['hermes_agent_proxy_only']).render(**context).strip()


def test_proxied_firewall_tag_makes_a_non_isolated_guest_proxy_only():
    assert _proxy_only(hermes_agent_is_isolated=False, host_tags=['hermes-isolated']) == 'True'


def test_direct_egress_guest_is_not_proxy_only():
    assert _proxy_only(hermes_agent_is_isolated=False, host_tags=['hermes-agent']) == 'False'


def test_guest_without_the_direct_egress_tag_is_proxy_only():
    assert _proxy_only(hermes_agent_is_isolated=False, host_tags=['ai', 'container']) == 'True'


def test_guest_without_inventory_tags_is_not_proxy_only():
    assert _proxy_only(hermes_agent_is_isolated=False) == 'False'


def test_isolated_guest_is_proxy_only():
    assert _proxy_only(hermes_agent_is_isolated=True) == 'True'


def test_gateway_environment_follows_proxy_only():
    main = (ROOT / 'roles/hermes_agent/tasks/main.yml').read_text()
    assert '(hermes_agent_proxy_environment if hermes_agent_proxy_only else {})' in main
