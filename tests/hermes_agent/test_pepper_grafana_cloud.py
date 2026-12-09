"""Offline Pepper Grafana Cloud boundary regressions."""
from jinja2 import Environment, StrictUndefined
from jinja2.nativetypes import NativeEnvironment

import yaml

from _pepper_identity_shared import ROOT, ROLE, _secret_path_filter, resolve


def test_grafana_cloud_leaf_and_fields_are_scoped_to_pepper():
    roster_path = ROOT / 'inventory/group_vars/all/openbao_secrets/11-roster-domains.yml'
    roster = yaml.safe_load(roster_path.read_text())
    paths = NativeEnvironment().from_string(
        roster['openbao_secrets_agent_extra_paths']['pepper']
    ).render(
        openbao_secrets_youtrack_url_path=roster['openbao_secrets_youtrack_url_path'],
        openbao_secrets_kv_mount='secret',
    )
    grafana_entry = next(
        path for path in paths
        if isinstance(path, dict) and path.get('service') == 'grafana-cloud'
    )
    assert _secret_path_filter()(grafana_entry).split('/') == [
        'ext-saas', 'grafana-cloud', 'main', 'rw'
    ]

    non_admin_path = _secret_path_filter()(
        {'service': 'firecrawl', 'instance': 'pepper', 'access': 'ro'},
        services=[{'zone': 'int', 'service': 'firecrawl', 'instances': ['pepper']}],
    )
    assert non_admin_path.split('/') == ['int', 'firecrawl', 'pepper', 'ro']

    own_url = 'https://grafana.example.test'
    own_token = 'pepper-fixture-token'
    own_fields = {'GRAFANA_CLOUD_URL': own_url, 'GRAFANA_CLOUD_TOKEN': own_token}
    pepper_context = {
        'hermes_agent_identity': 'pepper',
        'hermes_agent_id': 'pepper',
        'hermes_agent_bao': own_fields,
    }
    assert resolve('hermes_agent_grafana_cloud_url', pepper_context) == own_url
    assert resolve('hermes_agent_grafana_cloud_token', pepper_context) == own_token
    assert resolve('hermes_agent_grafana_cloud_url', {
        'hermes_agent_identity': 'hermes',
        'hermes_agent_id': 'hermes',
        'hermes_agent_bao': own_fields,
    }) == ''
    assert resolve('hermes_agent_grafana_cloud_token', {
        'hermes_agent_identity': 'hermes',
        'hermes_agent_id': 'hermes',
        'hermes_agent_bao': own_fields,
    }) == ''


def test_default_env_exports_only_grafana_cloud_url_and_token_for_pepper():
    source = (ROLE / 'templates/hermes-env.j2').read_text()
    start = source.index('# Grafana Cloud client credentials')
    end = source.index('# Zammad ITSM client', start)
    template = Environment(undefined=StrictUndefined).from_string(source[start:end])

    pepper = template.render(
        hermes_agent_id='pepper',
        hermes_agent_grafana_cloud_url='https://grafana.example.test',
        hermes_agent_grafana_cloud_token='GRAFANA-FIXTURE-TOKEN',
    )
    pepper_values = dict(
        line.split('=', 1) for line in pepper.splitlines() if line.startswith('GRAFANA_CLOUD_')
    )
    assert pepper_values == {
        'GRAFANA_CLOUD_URL': 'https://grafana.example.test',
        'GRAFANA_CLOUD_TOKEN': 'GRAFANA-FIXTURE-TOKEN',
    }
    assert not any('ADMIN' in key or 'MANAGEMENT' in key for key in pepper_values)

    other = template.render(
        hermes_agent_id='hermes',
        hermes_agent_grafana_cloud_url='https://unrelated.example.test',
        hermes_agent_grafana_cloud_token='UNRELATED-FIXTURE-TOKEN',
    )
    assert not any(line.startswith('GRAFANA_CLOUD_') for line in other.splitlines())
