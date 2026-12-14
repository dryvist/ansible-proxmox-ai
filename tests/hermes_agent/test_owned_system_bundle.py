"""The nix-hermes bundle output follows the system an agent owns, never an agent name."""
import yaml
from ansible.plugins.filter.core import FilterModule
from jinja2 import Environment

from _pepper_identity_shared import ROLE
from _role_files import role_defaults


def _render(expression, **context):
    env = Environment()
    env.filters.update(FilterModule().filters())
    return yaml.safe_load(env.from_string(expression).render(**context))


def _bundle_output(capabilities, owned_slugs):
    defaults = role_defaults(ROLE)
    return _render(
        defaults['hermes_agent_bundle_output'],
        hermes_agent_capabilities=capabilities,
        hermes_agent_owned_mcp_slugs=owned_slugs,
        hermes_agent_owned_system_bundles=defaults['hermes_agent_owned_system_bundles'],
    )


def test_an_explicit_bundle_output_capability_keeps_winning():
    assert _bundle_output({'bundle_output': 'custom-bundle'}, ['splunk']) == 'custom-bundle'


def test_owning_a_mapped_system_builds_that_systems_specialist_bundle():
    assert _bundle_output({}, ['splunk']) == 'splunk-specialist-bundle'


def test_owning_nothing_or_an_unmapped_system_keeps_the_default_bundle():
    assert _bundle_output({}, []) == 'hermes-bundle'
    assert _bundle_output({}, ['cribl']) == 'hermes-bundle'


def test_the_bundle_flake_ref_selects_the_resolved_output():
    defaults = role_defaults(ROLE)
    rendered = _render(
        defaults['hermes_agent_bundle_flake_ref'],
        hermes_agent_nix_hermes_flake='github:dryvist/nix-hermes',
        hermes_agent_bundle_output='splunk-specialist-bundle',
    )
    assert rendered == 'github:dryvist/nix-hermes#splunk-specialist-bundle'
