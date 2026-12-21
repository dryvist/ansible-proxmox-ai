"""Render the Hermes proxy policy offline."""
import os
import subprocess

import pytest
import yaml
from jinja2.nativetypes import NativeEnvironment

from _isolated_egress_shared import (
    INVALID_HOST_ERROR,
    MISSING_ENDPOINT_ERROR,
    ROOT,
    _verify_isolated_proxy_policy,
    endpoint_store,
)
from _role_files import role_defaults

@pytest.mark.parametrize('youtrack,valid,expected_error', [
    ('https://issues.example.test/mcp', True, None),
    ('https://fixture-user:fixture-password@issues.example.test/mcp?token=fixture-query', True, None),
    ('', False, MISSING_ENDPOINT_ERROR),
    ('https://.example.test/mcp', False, INVALID_HOST_ERROR),
    ('https://192.0.2.1/mcp', False, INVALID_HOST_ERROR),
])
def test_isolated_proxy_policy_is_exclusive_and_uses_endpoint_hosts(
        tmp_path, endpoint_store, youtrack, valid, expected_error):
    _verify_isolated_proxy_policy(tmp_path, endpoint_store, youtrack, valid,
                                  ['squid'], 'squid_group,localhost', expected_error=expected_error)

@pytest.mark.parametrize('tags,limit,prepared', [(['squid'], 'squid_group,localhost', False), ([], '', True)])
def test_each_isolated_identity_gets_its_own_allowlist(tmp_path, endpoint_store, tags, limit, prepared):
    _verify_isolated_proxy_policy(tmp_path, endpoint_store, 'https://issues.example.test/mcp', True, tags, limit,
                                  prepared=prepared, second=True)


def test_proxy_precedes_runtime_and_uses_the_shared_guest_role():
    site = yaml.safe_load((ROOT / 'playbooks/site.yml').read_text())
    imports = [p.get('import_playbook') for p in site]
    assert imports.index('agent-egress.yml') < imports.index('agents.yml') < imports.index('agent-runners.yml')
    plays = yaml.safe_load((ROOT / 'playbooks/agent-egress.yml').read_text())
    assert [p['hosts'] for p in plays] == ['hermes_agent_group', 'squid_group']
    assert plays[0]['pre_tasks'][0]['when'] == (
        'inventory_hostname in hermes_agent_isolated_hosts and not '
        '(hermes_agent_delivery_probe_only | default(false) | bool)')
    assert plays[0]['tasks'][0]['when'] == 'not (hermes_agent_delivery_probe_only | default(false) | bool)'
    assert 'hermes_runtime_install' in plays[0]['tags']
    egress = yaml.safe_load((ROOT / 'roles/hermes_agent/tasks/egress.yml').read_text())
    assert egress[0]['when'] == 'hermes_agent_is_isolated | bool'
    wiring = egress[-1]
    assert wiring['vars']['agent_guest_no_proxy'] == (
        '{{ agent_guest_loopback_no_proxy if hermes_agent_is_isolated | bool else agent_guest_no_proxy_default }}')
    assert wiring['vars']['agent_guest_proxy_system_wide'] is False
    assert wiring['block'][0]['ansible.builtin.include_role'] == dict(
        name='agent_guest', tasks_from='proxy', public=True)
    runtime = yaml.safe_load((ROOT / 'playbooks/agents.yml').read_text())[0]['tasks'][0]['block']
    call = next(t for t in runtime if t['name'] == 'Include hermes_agent role')
    assert 'environment' not in call
    proxy_tasks = yaml.safe_load((ROOT / 'roles/agent_guest/tasks/proxy_guest.yml').read_text())
    assert any(t.get('ansible.builtin.file', {}).get('path') == '{{ agent_guest_npm_prefix }}/etc'
               for t in proxy_tasks)


def test_non_isolated_guest_uses_proxy_environment_and_shared_bootstrap_hosts(tmp_path):
    install_hosts = yaml.safe_load(
        (ROOT / 'inventory/group_vars/all/02-agent-egress.yml').read_text())['hermes_agent_install_egress_hosts']
    hermes_defaults = role_defaults(ROOT / 'roles/hermes_agent')
    isolated_hosts = hermes_defaults['hermes_agent_isolated_install_egress_hosts']
    assert isolated_hosts == '{{ hermes_agent_install_egress_hosts }}'
    environment = NativeEnvironment()
    assert environment.from_string(isolated_hosts).render(
        hermes_agent_install_egress_hosts=install_hosts) == install_hosts

    squid_defaults = yaml.safe_load((ROOT / 'roles/squid/defaults/main.yml').read_text())
    bootstrap = squid_defaults['squid_egress_profiles']['hermes_bootstrap']
    assert bootstrap['group'] == 'hermes_agent_group'
    egress = yaml.safe_load((ROOT / 'inventory/group_vars/all/02-agent-egress.yml').read_text())
    runtime_hosts = egress['hermes_agent_runtime_egress_hosts']
    signin_hosts = egress['hermes_agent_signin_egress_hosts']
    assert environment.from_string(bootstrap['domains']).render(
        hermes_agent_install_egress_hosts=install_hosts,
        hermes_agent_runtime_egress_hosts=runtime_hosts,
        hermes_agent_signin_egress_hosts=signin_hosts,
        squid_npm_registry_domain=squid_defaults['squid_npm_registry_domain'],
    ) == [*install_hosts, *runtime_hosts, *signin_hosts, squid_defaults['squid_npm_registry_domain']]

    defaults = role_defaults(ROOT / 'roles/agent_guest')
    defaults.update(hermes_defaults)
    defaults.update(
        hermes_agent_install_egress_hosts=install_hosts,
        hermes_agent_identity='fixture-ordinary',
        hermes_agent_isolated=False,
        hermes_agent_is_isolated=False,
        agent_guest_proxy_host='proxy.example.test',
        agent_guest_proxy_port=3128,
        tofu_data={'domain': 'example.test'},
    )
    wiring = yaml.safe_load((ROOT / 'roles/hermes_agent/tasks/egress.yml').read_text())[-1]
    playbook = tmp_path / 'verify.yml'
    playbook.write_text(yaml.safe_dump([dict(
        name='Verify non-isolated Hermes proxy preparation',
        hosts='localhost', gather_facts=False, vars=defaults,
        tasks=[
            dict(wiring['block'][-1], vars=wiring['vars']),
            dict(name='Assert the guest receives the proxy environment', **{
                'ansible.builtin.assert': {'that': [
                    'hermes_agent_guest_environment | length > 0',
                    "hermes_agent_guest_environment.https_proxy == 'http://proxy.example.test:3128'",
                    'hermes_agent_guest_environment.no_proxy == agent_guest_no_proxy_default',
                    'hermes_agent_guest_environment.NO_PROXY == agent_guest_no_proxy_default',
                ]}}),
        ],
    )]))
    result = subprocess.run(
        ['ansible-playbook', str(playbook), '-i', 'localhost,', '-c', 'local'],
        env=dict(os.environ, ANSIBLE_LOCAL_TEMP=str(tmp_path / 'local')),
        text=True, capture_output=True, check=False)
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'Assert the guest receives the proxy environment' in result.stdout
