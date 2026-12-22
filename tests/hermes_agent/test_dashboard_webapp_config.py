import json
import subprocess
import sys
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


def test_trusted_proxies_must_be_addresses(tmp_path):
    playbook = tmp_path / 'play.yml'
    playbook.write_text(yaml.safe_dump([{
        'hosts': 'localhost', 'gather_facts': False, 'connection': 'local',
        'tasks': [{'ansible.builtin.import_tasks': str(TEMPLATES.parent / 'tasks/assert_webapp.yml')}],
    }]))

    def check(*proxies):
        return subprocess.run(
            ['ansible-playbook', '-i', 'localhost,', str(playbook), '-e',
             json.dumps({'hermes_agent_webapp_trusted_proxies': proxies,
                         'ansible_python_interpreter': sys.executable})],
            cwd=TEMPLATES.parents[2], capture_output=True, text=True)

    good = check('192.0.2.10', '192.0.2.0/24')
    assert good.returncode == 0, good.stdout + good.stderr
    bad = check('192.0.2.10', 'proxy.example.test')
    assert bad.returncode != 0
    assert 'is not an IP network address' in bad.stdout
