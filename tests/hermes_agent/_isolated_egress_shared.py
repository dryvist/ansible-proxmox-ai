"""Shared fixtures and render assertions for isolated egress tests."""
import os
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
from threading import Thread
from urllib.parse import urlsplit

import pytest
import yaml
from jinja2.nativetypes import NativeEnvironment

from _role_files import role_defaults

ROOT = Path(__file__).resolve().parents[2]
MISSING_ENDPOINT_ERROR = "An isolated identity's proxy requires its client endpoint URLs from its own identity domain"
INVALID_HOST_ERROR = 'Isolated egress requires a DNS hostname'
# Each isolated identity reads the shared YouTrack URL leaf through its own AppRole.
PRIMARY_SECRET_PATH = '/v1/config/data/youtrack/main'


def roster_domains():
    return yaml.safe_load((ROOT / 'inventory/group_vars/all/openbao_secrets/11-roster-domains.yml').read_text())


@pytest.fixture
def endpoint_store():
    """Exercise the shared AppRole reader against a loopback-only KV v2 fixture."""
    state = dict(data={}, status=200, requests=[], role_logins=[], read_tokens=[])

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            state['requests'].append(self.path)
            path = urlsplit(self.path).path
            if path == '/v1/sys/health':
                status, data = 200, {'initialized': True, 'sealed': False, 'standby': False}
            elif path == '/v1/auth/token/lookup-self':
                assert self.headers.get('X-Vault-Token') == 'fixture-approle-token'
                status, data = 200, {'data': {'policies': ['fixture-reader']}}
            elif path == PRIMARY_SECRET_PATH:
                state['read_tokens'].append(self.headers.get('X-Vault-Token'))
                assert self.headers.get('X-Vault-Token') == 'fixture-approle-token'
                values = {field: state['data'][field]
                          for field in ('YOUTRACK_MAIN_URL',) if field in state['data']}
                status, data = state['status'], {'data': {'data': values, 'metadata': {}}}
            else:
                status, data = 404, {'errors': ['Unexpected fixture path']}
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())

        def do_POST(self):
            path = urlsplit(self.path).path
            content_length = int(self.headers.get('Content-Length', '0'))
            body = self.rfile.read(content_length)
            state['requests'].append(self.path)
            if path == '/v1/auth/approle/login':
                state['role_logins'].append(json.loads(body))
                status, data = 200, {'auth': {
                    'client_token': 'fixture-approle-token',
                    'accessor': 'fixture-accessor',
                    'policies': ['fixture-reader'],
                    'token_policies': ['fixture-reader'],
                    'lease_duration': 3600,
                    'renewable': True,
                }}
            else:
                status, data = 404, {'errors': ['Unexpected fixture path']}
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())

        def log_message(self, *_):
            pass

    server = ThreadingHTTPServer(('localhost', 0), Handler)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f'http://localhost:{server.server_port}', state
    finally:
        server.shutdown()
        thread.join()
        server.server_close()

def _verify_isolated_proxy_policy(tmp_path, endpoint_store, youtrack, valid, tags, limit,
                                  prepared=False, rendered=True, expected_error=None, second=None,
                                  notion=False):
    address, store = endpoint_store
    store['data'] = dict(
        YOUTRACK_MAIN_URL=youtrack,
    )
    defaults = role_defaults(ROOT / 'roles/agent_guest')
    defaults.update(yaml.safe_load((ROOT / 'roles/squid/defaults/main.yml').read_text()))
    install_hosts = yaml.safe_load(
        (ROOT / 'inventory/group_vars/all/02-agent-egress.yml').read_text())['hermes_agent_install_egress_hosts']
    egress = yaml.safe_load((ROOT / 'inventory/group_vars/all/02-agent-egress.yml').read_text())
    defaults['hermes_agent_install_egress_hosts'] = install_hosts
    defaults['hermes_agent_runtime_egress_hosts'] = egress['hermes_agent_runtime_egress_hosts']
    defaults['hermes_agent_notion_api_host'] = egress['hermes_agent_notion_api_host']
    defaults['hermes_agent_signin_egress_hosts'] = egress['hermes_agent_signin_egress_hosts']
    assert any(
        host == 'slack.com' or host.endswith('.slack.com')
        for host in (
            urlsplit(f'//{domain}').hostname or ''
            for domain in egress['hermes_agent_runtime_egress_hosts']
        )
    )
    assert {'.slack.com'} <= set(egress['hermes_agent_runtime_egress_hosts'])
    bootstrap = defaults['squid_egress_profiles']['hermes_bootstrap']
    assert bootstrap['group'] == 'hermes_agent_group'
    assert bootstrap['domains'] == (
        '{{ hermes_agent_install_egress_hosts + hermes_agent_runtime_egress_hosts'
        ' + hermes_agent_signin_egress_hosts + [squid_npm_registry_domain] }}')
    roster = yaml.safe_load((ROOT / 'inventory/group_vars/all/01-agent-roster.yml').read_text())
    defaults['hermes_agent_isolated_hosts'] = roster['hermes_agent_isolated_hosts']
    defaults['hermes_agent_notion_hosts'] = roster['hermes_agent_notion_hosts']
    defaults['ai_agents'] = ({'example-notion': {
        'secret_paths': [{'service': 'notion', 'access': 'ro'}],
    }} if notion else {})
    endpoints = dict(
        # No agent facts, secrets or client hostname inventory are available.
        hermes_agent_bao="{{ undef('The proxy cannot use the agent play secret view') }}",
    )
    roster = roster_domains()
    seed_vars = yaml.safe_load((ROOT / 'inventory/group_vars/all/openbao_secrets/00-seed-vars.yml').read_text())
    domain_groups = NativeEnvironment().from_string(
        roster['openbao_secrets_domain_groups']
    ).render(ai_agents={'example-tracker': {'container': 'fixture-tracker'},
                        'example-isolated': {'container': 'fixture-isolated'}})
    assert domain_groups['example-tracker'] == ['llm_router_group', 'hermes_agent_group']
    defaults.update(
        agent_guest_proxy_host='proxy.example.test', agent_guest_proxy_port=3128,
        agent_guest_no_proxy='{{ agent_guest_loopback_no_proxy }}',
        hermes_agent_isolated_openbao_host='secrets.example.test',
        openbao_secrets_kv_mount=seed_vars['openbao_secrets_kv_mount'],
        openbao_secrets_youtrack_url_path=roster['openbao_secrets_youtrack_url_path'],
        openbao_secrets_domain_groups=domain_groups, openbao_secrets_active_groups=[],
        ansible_managed='fixture',
        tofu_data={'constants': {'service_ports': {'squid_proxy': 3128}}},
    )
    inventory = tmp_path / 'inventory.yml'
    inventory.write_text(yaml.safe_dump(dict(all=dict(children=dict(
        hermes_agent_group=dict(hosts={
            'fixture-tracker': dict(hermes_agent_identity='example-tracker', hermes_agent_isolated=True,
                                    container_mac='00:00:5e:00:53:01', ansible_connection='local', **endpoints),
            'fixture-ordinary': dict(hermes_agent_identity='hermes',
                                     container_mac='00:00:5e:00:53:02'),
            **({'fixture-notion': dict(hermes_agent_id='example-notion',
                                       container_mac='00:00:5e:00:53:04')} if notion else {}),
            **({'fixture-isolated': dict(hermes_agent_identity='example-isolated', hermes_agent_isolated=True,
                                         container_mac='00:00:5e:00:53:03', ansible_connection='local',
                                         **endpoints)} if second else {})}),
        ai_agent_pool_group=dict(hosts={'fixture-tracker': {}, 'fixture-ordinary': {}}),
        squid_group=dict(hosts={'proxy-fixture': dict(ansible_connection='local')}),
    )))))
    prep, proxy_play = yaml.safe_load((ROOT / 'playbooks/agent-egress.yml').read_text())
    # Keep both production plays' selection and endpoint reads. Exercise the
    # preparation's domain projection without writing guest files or services.
    prep.pop('become')
    prep['vars'] = defaults
    for task in prep.get('pre_tasks', []):
        task['ansible.builtin.include_tasks'] = str(ROOT / 'playbooks' / task['ansible.builtin.include_tasks'])
    prep['tasks'][0]['ansible.builtin.include_role']['tasks_from'] = 'egress_domains'
    prep['tasks'][0]['when'] = 'hermes_agent_isolated | default(false) | bool'
    fetch = proxy_play['tasks'][0]['block'][0].copy()
    fetch['ansible.builtin.include_tasks'] = str(ROOT / 'playbooks' / fetch['ansible.builtin.include_tasks'])
    resolver = yaml.safe_load((ROOT / 'roles/squid/tasks/main.yml').read_text())[0]
    tasks = [fetch, dict(name='Resolve the production squid inputs', **{'ansible.builtin.include_role': dict(
        name='squid', tasks_from='isolated_egress')},
        **{k: v for k, v in resolver.items() if k in ('loop', 'loop_control', 'when')})]
    policy_assertions = [
        "'acl isolated_fixture_tracker_clients arp 00:00:5e:00:53:01' in _squid",
        "'00:00:5e:00:53:02' not in _squid.split('acl isolated_fixture_tracker_clients arp ')[1].splitlines()[0]",
        "'00:00:5e:00:53:02' in _squid.split('acl ai_proxied_clients arp ')[1].splitlines()[0]",
        "_squid.index('http_access deny isolated_fixture_tracker_clients')"
        " < _squid.index('http_access allow ai_proxied_clients')",
        "_squid.index('http_access deny isolated_fixture_tracker_clients')"
        " < _squid.index('http_access allow hermes_bootstrap_clients')",
        "'http_access allow hermes_bootstrap_clients hermes_bootstrap_domains' in _squid",
        "_bootstrap_domains | sort == _expected_bootstrap_domains | sort",
        "'http_access deny all' in _squid",
    ]
    if second:
        policy_assertions.extend([
            "'acl isolated_fixture_isolated_clients arp 00:00:5e:00:53:03' in _squid",
            "_squid.index('http_access deny isolated_fixture_isolated_clients')"
            " < _squid.index('http_access allow ai_proxied_clients')",
            "_squid.index('http_access deny isolated_fixture_isolated_clients')"
            " < _squid.index('http_access allow hermes_bootstrap_clients')",
            "_second_domains | sort == _expected_domains | sort",
        ])
    if notion:
        policy_assertions.extend([
            "_notion_clients == ['00:00:5e:00:53:04']",
            "'00:00:5e:00:53:02' not in _notion_clients",
            "'http_access allow hermes_notion_clients hermes_notion_domains' in _squid",
            "'api.notion.com' in _notion_domains",
            "'api.notion.com' not in _bootstrap_domains",
        ])
    policy_assertions.extend([
        "'fixture-password' not in _squid",
        "'fixture-query' not in _squid",
        "_tracker_domains | sort == _expected_domains | sort",
        "'api.openai.com' not in _tracker_domains",
        "'api.anthropic.com' not in _tracker_domains",
        "agent_guest_proxy_env.no_proxy == agent_guest_loopback_no_proxy",
        "agent_guest_proxy_env.NO_PROXY == agent_guest_loopback_no_proxy",
        "agent_guest_proxy_env.https_proxy == agent_guest_proxy_url",
        "agent_guest_proxy_url in _manager",
        "agent_guest_loopback_no_proxy in _manager",
        "('noproxy=' ~ agent_guest_loopback_no_proxy) in _npm",
    ])
    tasks += [
        dict(name='Render the production proxy templates', **{'ansible.builtin.set_fact': dict(
            _squid="{{ lookup('template', '" + str(ROOT / 'roles/squid/templates/squid.conf.j2') + "') }}",
            _manager="{{ lookup('template', '" + str(ROOT / 'roles/agent_guest/templates/proxy/systemd-proxy.conf.j2')
                     + "') }}",
            _npm="{{ lookup('template', '" + str(ROOT / 'roles/agent_guest/templates/proxy/npmrc.j2') + "') }}")}),
        dict(name='Check the identity boundary and shared environment',
             **{'ansible.builtin.assert': {'that': policy_assertions}}, vars=dict(
            _tracker_domains="{{ (_squid.split('acl isolated_fixture_tracker_domains dstdomain -n ')[1].split('\n')[0]).split() }}",
            _second_domains=("{{ (_squid.split('acl isolated_fixture_isolated_domains dstdomain -n ')[1].split('\n')[0])"
                             ".split() }}" if second else ''),
            _bootstrap_domains="{{ (_squid.split('acl hermes_bootstrap_domains dstdomain -n ')[1].splitlines()[0]).split() }}",
            _notion_clients=("{{ (_squid.split('acl hermes_notion_clients arp ')[1].splitlines()[0]).split() }}"
                             if notion else ''),
            _notion_domains=("{{ (_squid.split('acl hermes_notion_domains dstdomain -n ')[1].splitlines()[0]).split() }}"
                             if notion else ''),
            _expected_bootstrap_domains=[*install_hosts, *egress['hermes_agent_runtime_egress_hosts'],
                                         *egress['hermes_agent_signin_egress_hosts'],
                                         defaults['squid_npm_registry_domain']],
            _expected_domains=list(dict.fromkeys([
                '.slack.com', defaults['squid_npm_registry_domain'], *egress['hermes_agent_signin_egress_hosts'],
                *install_hosts,
                'llm.pve.example.test', 'issues.example.test', 'secrets.example.test'])))),
    ]
    playbook = tmp_path / 'verify.yml'
    playbook.write_text(yaml.safe_dump([
        prep,
        dict(name='Verify isolated egress', hosts='squid_group', gather_facts=False,
             vars=defaults, tasks=tasks, tags=proxy_play['tags']),
    ]))
    result = subprocess.run(
        ['ansible-playbook', str(playbook), '-i', str(inventory), '-c', 'local']
        + (['--tags', ','.join(tags)] if tags else []) + (['--limit', limit] if limit else []),
        env=dict(os.environ, ANSIBLE_LOCAL_TEMP=str(tmp_path / 'local'),
                 SECRET_STORE_ADDR=address,
                 OPENBAO_APPROLE_EXAMPLE_TRACKER_ROLE_ID='fixture-role-id',
                 OPENBAO_APPROLE_EXAMPLE_TRACKER_SECRET_ID='fixture-secret-id',
                 OPENBAO_APPROLE_EXAMPLE_ISOLATED_ROLE_ID='fixture-second-role-id',
                 OPENBAO_APPROLE_EXAMPLE_ISOLATED_SECRET_ID='fixture-second-secret-id',
                 BAO_TOKEN='fixture-converge-token',
                 PROXMOX_SUBDOMAIN='pve.example.test',
                 ANSIBLE_OPENTELEMETRY_ENABLED='true',
                 ANSIBLE_OPENTELEMETRY_STORE_SPANS_IN_FILE='/dev/null'),
        text=True, capture_output=True, check=False)
    assert result.returncode == (0 if valid else 2), (
        result.stdout + result.stderr
        + f"\nOpenBao request paths: {[urlsplit(path).path for path in store['requests']]}"
    )
    expected_fetches = int(prepared) + int(rendered)
    expected_reads = expected_fetches * (1 + int(bool(second)))
    actual_reads = sum(urlsplit(path).path in {PRIMARY_SECRET_PATH}
                       for path in store['requests'])
    assert actual_reads == expected_reads, result.stdout + result.stderr
    logins = [{'role_id': 'fixture-role-id', 'secret_id': 'fixture-secret-id'}] + (
        [{'role_id': 'fixture-second-role-id', 'secret_id': 'fixture-second-secret-id'}] if second else [])
    assert sorted(store['role_logins'], key=str) == sorted(logins * expected_fetches, key=str)
    assert store['read_tokens'] == ['fixture-approle-token'] * expected_reads
    if valid:
        assert ('Check the identity boundary and shared environment' in result.stdout) is rendered
        preparation = result.stdout.split('PLAY [Verify isolated egress]')[0]
        assert ('Validate and project each isolated endpoint hostname' in preparation) is prepared
    assert all(urlsplit(path).path in {
        '/v1/sys/health', '/v1/auth/approle/login', PRIMARY_SECRET_PATH,
        '/v1/auth/token/lookup-self',
    } for path in store['requests'])
    assert 'fixture-password' not in result.stdout + result.stderr
    assert 'fixture-private-token' not in result.stdout + result.stderr
    assert 'fixture-converge-token' not in result.stdout + result.stderr
    if expected_error:
        assert expected_error in result.stdout
