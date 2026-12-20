import json
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

TEMPLATES = Path(__file__).resolve().parents[2] / 'roles/hermes_agent/templates'
BASE = {
    'hermes_agent_dashboard_public_url': 'https://agent.example.test',
    'hermes_agent_dashboard_oidc_issuer': 'https://auth.example.test',
    'hermes_agent_dashboard_oidc_client_id': 'agent-dashboard',
    'hermes_agent_webapp_trusted_proxies': ['192.0.2.10/32'],
    'hermes_agent_webapp_port': 9120,
}


def render(webapp):
    env = Environment(loader=FileSystemLoader(TEMPLATES), trim_blocks=True)
    env.filters['bool'] = bool  # stands in for Ansible's filter; inputs here are real booleans
    env.filters['to_json'] = json.dumps
    text = env.get_template('config-dashboard.yaml.j2').render(**BASE, hermes_agent_webapp_enabled=webapp)
    return yaml.safe_load(text)


def test_webapp_off_keeps_the_dashboard_only():
    config = render(False)
    assert 'webapp' not in config
    assert 'trusted_proxies' not in config['dashboard']
    assert config['dashboard']['oauth']['self_hosted']['scopes'] == 'openid profile email'


def test_webapp_on_adds_the_listener_proxies_and_refresh_scope():
    config = render(True)
    assert config['webapp'] == {'enabled': True, 'host': '0.0.0.0', 'port': 9120,
                                'public_url': 'https://agent.example.test'}
    assert config['dashboard']['trusted_proxies'] == ['192.0.2.10/32']
    assert config['dashboard']['oauth']['self_hosted']['scopes'].endswith(' offline_access')
