"""The research posture's proxy hostnames and its inventory switch."""

from _collection_paths import hermes_role_root
import re
from pathlib import Path

import yaml
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).resolve().parents[2]
ROLE = hermes_role_root("hermes_agent")


def test_proxy_hostnames_follow_the_posture():
    project, research_hosts = yaml.safe_load((ROLE / 'tasks/egress_domains.yml').read_text())[1:3]
    env = NativeEnvironment()
    env.filters['bool'] = bool
    names = lambda research: env.from_string(project['loop']).render(_hermes_agent_egress_research=research)
    assert names(False) == ['hermes_agent_isolated_router_host', 'hermes_agent_isolated_youtrack_host',
                            'hermes_agent_isolated_openbao_host']
    assert names(True) == ['hermes_agent_isolated_router_host', 'hermes_agent_isolated_openbao_host']
    extra = lambda research, inventory: env.from_string(research_hosts['loop']).render(
        _hermes_agent_egress_research=research, hermes_agent_egress_inventory=inventory,
        hermes_agent_research_egress_hosts=['fallback.example.test'])
    assert extra(False, {'hermes_agent_research_egress_hosts': ['search.example.test']}) == []
    assert extra(True, {'hermes_agent_research_egress_hosts': ['search.example.test']}) == [
        'search.example.test']
    assert extra(True, {}) == ['fallback.example.test']
    assert research_hosts['ansible.builtin.include_tasks'] == 'egress_host.yml'
    assert research_hosts['vars']['_hermes_agent_egress_host'] == '{{ item }}'


def test_proxy_play_reads_no_client_endpoint_in_the_research_posture():
    client, skip = yaml.safe_load((ROOT / 'playbooks/tasks/isolated_egress_endpoints.yml').read_text())
    assert client['when'] == '_isolated_egress_clients | length > 0'
    assert skip['when'] == '_isolated_egress_clients | length == 0'
    assert skip['ansible.builtin.set_fact'] == {'squid_isolated_endpoint_hosts_by_identity': {}}
    assert 'hermes_agent_research_enabled' in client['vars']['_isolated_egress_clients']
    assert client['vars'] == skip['vars']


def test_inventory_selects_research_unless_tagged_youtrack_client():
    inventory = yaml.safe_load(
        (ROOT / 'inventory/group_vars/hermes_agent_group/95-isolated.yml').read_text())
    research = NativeEnvironment().from_string(inventory['hermes_agent_research_enabled'])
    assert research.render() is True
    assert research.render(host_tags=['hermes-agent', 'hermes-isolated']) is True
    assert research.render(host_tags=['hermes-agent', 'hermes-isolated', 'youtrack-client']) is False
    hosts = inventory['hermes_agent_research_egress_hosts']
    assert hosts
    assert {'duckduckgo.com', 'html.duckduckgo.com', 'lite.duckduckgo.com', 'search.yahoo.com',
            'www.mojeek.com', 'www.startpage.com', 'search.brave.com', 'en.wikipedia.org',
            'grokipedia.com'} <= set(hosts)
    for host in hosts:
        assert re.fullmatch(r'[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+', host)


def test_firecrawl_host_needs_research_and_enabled_and_telemetry_is_always_admitted():
    task = next(t for t in yaml.safe_load((ROLE / 'tasks/egress_domains.yml').read_text())
                if t.get('name') == 'Validate and project the Firecrawl and telemetry hostnames')
    env = NativeEnvironment()
    env.filters['bool'] = bool
    hosts = dict(hermes_agent_isolated_firecrawl_host='firecrawl.example.test',
                 hermes_agent_isolated_otel_host='otel.example.test')

    def admitted(research, enabled, firecrawl_url='https://firecrawl.example.test',
                 otel_url='https://otel.example.test'):
        return env.from_string(task['loop']).render(
            _hermes_agent_egress_research=research, hermes_agent_firecrawl_enabled=enabled,
            hermes_agent_firecrawl_api_url=firecrawl_url, hermes_agent_otel_endpoint=otel_url, **hosts)

    assert admitted(False, True) == ['otel.example.test']
    assert admitted(True, True) == ['firecrawl.example.test', 'otel.example.test']
    assert admitted(True, False) == ['otel.example.test']
    assert admitted(True, True, firecrawl_url='') == ['otel.example.test']
    assert admitted(False, True, otel_url='') == []


def test_web_backend_comes_from_one_variable_except_the_public_gateway():
    for name in ('config.yaml.j2', 'config-profile.yaml.j2'):
        text = (ROLE / 'templates' / name).read_text()
        assert re.search(r'^  backend: \{\{ hermes_agent_web_backend \}\}$', text, re.M), name
        assert 'backend: ddgs' not in text and 'backend: firecrawl' not in text, name
    gateway = (ROLE / 'templates/config-public-gateway.yaml.j2').read_text()
    assert re.search(r'^  backend: \{\{ hermes_agent_public_gateway_web_backend \}\}$', gateway, re.M)
    defaults = yaml.safe_load((ROLE / 'defaults/main/52-github-public-gateway.yml').read_text())
    assert defaults['hermes_agent_public_gateway_web_backend'] == 'ddgs'
