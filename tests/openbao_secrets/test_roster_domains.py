"""Roster-backed OpenBao domains preserve the static and identity views."""

import re
from pathlib import Path

import yaml
from jinja2.nativetypes import NativeEnvironment


REPO_ROOT = Path(__file__).resolve().parents[2]
DOMAIN_DEFAULTS = REPO_ROOT / "inventory/group_vars/all/openbao_secrets/10-domains.yml"
ROSTER_DEFAULTS = REPO_ROOT / "inventory/group_vars/all/openbao_secrets/11-roster-domains.yml"
AGENT_ROSTER_DEFAULTS = REPO_ROOT / "inventory/group_vars/all/01-agent-roster.yml"
IDENTITY_DEFAULTS = REPO_ROOT / "inventory/group_vars/all/openbao_secrets/10-domains-identities.yml"
AGENT_DEFAULTS = REPO_ROOT / "inventory/group_vars/hermes_agent_group/00-agent-settings.yml"
ROSTER = {"splunk-heimdall": {"container": "splunk-heimdall", "owns": ["splunk"]}}
TWO_AGENT_ROSTER = {"a-x": {"owns": []}, "b-y": {"owns": []}}
READER_DOMAIN_NAMES = {"llm-router-agent-keys", "agentgateway-agent-keys"}


def _static_domains() -> list:
    """The static domain list: the fleet part, then the identity part (10-domains.yml concatenates them)."""
    fleet = yaml.safe_load(DOMAIN_DEFAULTS.read_text(encoding="utf-8"))["_openbao_secrets_static_domains_fleet"]
    identities = yaml.safe_load(IDENTITY_DEFAULTS.read_text(encoding="utf-8"))[
        "_openbao_secrets_static_domains_identities"
    ]
    return fleet + identities


def _gateway_key_fields(ai_agents, registry=None):
    vars_file = yaml.safe_load(AGENT_ROSTER_DEFAULTS.read_text(encoding="utf-8"))
    callers = {**(registry or {}), **{name: {} for name in ai_agents}}
    environment = NativeEnvironment()
    return environment.from_string(vars_file["ai_agent_gateway_key_fields"]).render(
        ai_callers=callers,
        agent_callers_registry=registry or {},
        ai_agent_gateway_key_field_overrides=vars_file["ai_agent_gateway_key_field_overrides"],
    )


def _render_domains(ai_agents, registry=None):
    defaults = yaml.safe_load(DOMAIN_DEFAULTS.read_text(encoding="utf-8"))
    roster = yaml.safe_load(ROSTER_DEFAULTS.read_text(encoding="utf-8"))
    owners = {
        slug: agent_name
        for agent_name, agent in ai_agents.items()
        for slug in agent.get("owns", [])
    }
    return NativeEnvironment().from_string(roster["openbao_secrets_domains"]).render(
        _openbao_secrets_static_domains=_static_domains(),
        ai_agents=ai_agents,
        ai_agent_owner=owners,
        ai_agent_gateway_key_fields=_gateway_key_fields(ai_agents, registry),
        openbao_secrets_gateway_key_path_overrides=roster[
            "openbao_secrets_gateway_key_path_overrides"
        ],
    )


def _render_optional_domains(ai_agents, registry=None):
    defaults = yaml.safe_load(DOMAIN_DEFAULTS.read_text(encoding="utf-8"))
    roster = yaml.safe_load(ROSTER_DEFAULTS.read_text(encoding="utf-8"))
    return NativeEnvironment().from_string(roster["openbao_secrets_optional_domains"]).render(
        _openbao_secrets_static_optional_domains=defaults[
            "_openbao_secrets_static_optional_domains"
        ],
        ai_agents=ai_agents,
        ai_agent_gateway_key_fields=_gateway_key_fields(ai_agents, registry),
    )


def test_empty_roster_keeps_static_domain_lists_unchanged():
    defaults = yaml.safe_load(DOMAIN_DEFAULTS.read_text(encoding="utf-8"))
    domains = _render_domains({})

    assert domains == _static_domains()
    assert READER_DOMAIN_NAMES.isdisjoint({domain["name"] for domain in domains})
    assert _render_optional_domains({}) == defaults["_openbao_secrets_static_optional_domains"]


def test_donna_domain_adds_only_the_optional_slack_vendor_path():
    (domain,) = [d for d in _static_domains() if d["name"] == "donna"]

    assert domain["paths"] == [
        "ai/donna",
        {"mount": "secrets-external", "path": "slack/donna/rw", "optional": True},
    ]


def test_jarvis_domain_adds_only_the_optional_slack_vendor_path():
    (domain,) = [d for d in _static_domains() if d["name"] == "jarvis"]

    assert domain["paths"] == [
        "ai/jarvis",
        {"mount": "secrets-external", "path": "slack/jarvis/rw", "optional": True},
    ]


def test_roster_agent_gets_its_paths_and_owned_mcp_paths():
    domains = _render_domains(ROSTER)

    assert [domain for domain in domains if domain["name"] == "splunk-heimdall"] == [
        {
            "name": "splunk-heimdall",
            "paths": [
                {"path": "ai/splunk-heimdall", "optional": True},
                "apps/splunk-heimdall",
                {"path": "apps/splunk-heimdall-gw", "optional": True},
                "ai/mcp/splunk",
            ],
            "required": True,
        }
    ]


def test_container_less_agent_that_owns_nothing_gets_no_domain_of_its_own():
    # Its leaves are read by the reader domains, so it needs no AppRole login of its own.
    by_name = {domain["name"]: domain for domain in _render_domains({"ci-fixer": {"owns": []}})}

    assert "ci-fixer" not in by_name
    assert "apps/ci-fixer" in by_name["llm-router-agent-keys"]["paths"]
    assert {"path": "apps/ci-fixer-gw", "optional": True} in by_name["agentgateway-agent-keys"]["paths"]


def test_container_less_owner_reads_only_its_seeded_apps_leaf_and_owned_mcp():
    # A container-less owner has no runtime that reads ai/<agent>, so strict reads need only apps/<agent>.
    domains = _render_domains({"ci-fixer": {"owns": ["github"]}})
    (domain,) = [domain for domain in domains if domain["name"] == "ci-fixer"]
    required = [path for path in domain["paths"] if not isinstance(path, dict)]
    assert required == ["apps/ci-fixer", "ai/mcp/github"]
    assert domain["required"] is True


def test_owned_mcp_paths_are_removed_from_legacy_domains():
    domains = _render_domains(ROSTER)
    legacy_domains = [domain for domain in domains if domain["name"] != "splunk-heimdall"]

    assert all("ai/mcp/splunk" not in domain["paths"] for domain in legacy_domains)


def test_registry_callers_get_a_gateway_leaf_but_no_domain_of_their_own():
    registry = {"example-harness": {"trust_tier": "trusted"}}
    domains = _render_domains(TWO_AGENT_ROSTER, registry)
    by_name = {domain["name"]: domain for domain in domains}

    # Every caller leaf is optional at fetch; the gateway role separately
    # asserts that roster-agent keys exist before it deploys.
    assert by_name["agentgateway-agent-keys"]["paths"] == [
        {"path": "apps/example-harness-gw", "optional": True},
        {"path": "apps/a-x-gw", "optional": True},
        {"path": "apps/b-y-gw", "optional": True},
    ]
    assert by_name["llm-router-agent-keys"]["paths"] == ["apps/a-x", "apps/b-y"]
    assert "example-harness" not in by_name


def test_agent_evals_int_leaf_preserves_legacy_gateway_caller_paths():
    registry = {
        "example-harness": {"trust_tier": "trusted"},
        "agent-evals": {"trust_tier": "trusted"},
    }
    domains = _render_domains(TWO_AGENT_ROSTER, registry)
    by_name = {domain["name"]: domain for domain in domains}

    assert _gateway_key_fields(TWO_AGENT_ROSTER, registry) == {
        "example-harness": "example_harness_agentgateway_key",
        "agent-evals": "AGENTGATEWAY_AGENT_EVALS_RW_API_KEY",
        "a-x": "a_x_agentgateway_key",
        "b-y": "b_y_agentgateway_key",
    }
    assert by_name["agentgateway-agent-keys"]["paths"] == [
        {"path": "apps/example-harness-gw", "optional": True},
        {
            "mount": "int",
            "path": "agentgateway/agent-evals/rw",
            "optional": True,
            "enabled": "{{ agentgateway_agent_evals_key_enabled | default(false) | bool }}",
        },
        {"path": "apps/a-x-gw", "optional": True},
        {"path": "apps/b-y-gw", "optional": True},
    ]


def test_registry_callers_alone_still_get_the_gateway_reader_domain():
    registry = {"example-harness": {"trust_tier": "trusted"}}
    by_name = {domain["name"]: domain for domain in _render_domains({}, registry)}

    assert by_name["agentgateway-agent-keys"]["paths"] == [
        {"path": "apps/example-harness-gw", "optional": True}
    ]
    assert "llm-router-agent-keys" not in by_name
    assert _render_optional_domains({}, registry) == [
        *_render_optional_domains({}),
        "agentgateway-agent-keys",
    ]


def test_registry_caller_without_gateway_key_gets_no_gateway_secret_leaf():
    registry = {"example-public": {"trust_tier": "public", "gateway_key": False}}
    domains = _render_domains({}, registry)

    assert all(
        {"path": "apps/example-public-gw", "optional": True} not in domain.get("paths", [])
        for domain in domains
    )
    assert "agentgateway-agent-keys" not in {domain["name"] for domain in domains}
    assert "agentgateway-agent-keys" not in _render_optional_domains({}, registry)


def test_domain_names_map_to_distinct_approle_env_prefixes():
    for domains in (_static_domains(), _render_domains(ROSTER), _render_domains(TWO_AGENT_ROSTER)):
        env_prefixes = [
            re.sub(r"[^A-Z0-9]", "_", domain["name"].upper())
            for domain in domains
        ]
        assert len(env_prefixes) == len(set(env_prefixes))



def test_reader_domains_cover_each_roster_key_family_and_are_optional():
    domains = _render_domains(TWO_AGENT_ROSTER)
    by_name = {domain["name"]: domain for domain in domains}

    assert by_name["llm-router-agent-keys"] == {
        "name": "llm-router-agent-keys",
        "paths": ["apps/a-x", "apps/b-y"],
    }
    assert by_name["agentgateway-agent-keys"] == {
        "name": "agentgateway-agent-keys",
        "paths": [
            {"path": "apps/a-x-gw", "optional": True},
            {"path": "apps/b-y-gw", "optional": True},
        ],
    }

    optional_domains = _render_optional_domains(TWO_AGENT_ROSTER)
    assert optional_domains == [
        *_render_optional_domains({}),
        "llm-router-agent-keys",
        "agentgateway-agent-keys",
    ]
    assert READER_DOMAIN_NAMES <= set(optional_domains)
    assert {"a-x", "b-y"}.isdisjoint(optional_domains)


def test_roster_domain_is_selected_by_the_container_identity():
    domains = _render_domains(ROSTER)
    domain_values = {domain["name"]: {"selected": domain["name"]} for domain in domains}
    agent_vars = yaml.safe_load(AGENT_DEFAULTS.read_text(encoding="utf-8"))
    environment = NativeEnvironment()
    environment.filters["combine"] = lambda left, right: {**left, **right}
    selected = environment.from_string(agent_vars["hermes_agent_bao"]).render(
        hermes_agent_identity="splunk-heimdall",
        hermes_agent_bao_local_llm_layer=True,
        bao_local_llm_secrets={"unrelated": "local-llm"},
        openbao_secrets_by_domain=domain_values,
    )

    assert selected == {"selected": "splunk-heimdall"}


def test_each_hermes_identity_reads_only_its_own_optional_gateway_leaf():
    identities = {
        "hermes": {"container": "hermes-agent", "owns": []},
        "hermes-private": {"container": "hermes-private", "owns": []},
    }
    by_name = {domain["name"]: domain for domain in _render_domains(identities)}

    for identity, other in (("hermes", "hermes-private"), ("hermes-private", "hermes")):
        domain = by_name[identity]
        assert {"path": f"apps/{identity}-gw", "optional": True} in domain["paths"]
        assert f"apps/{other}-gw" not in domain["paths"]
APP_LOGINS = yaml.safe_load((REPO_ROOT / "tests/fixtures/agent_app_logins.yml").read_text(encoding="utf-8"))
# The reader domains the inventory listed by hand before they came from the shared rows.
HAND_LISTED_READERS = [
    "vikunja-read", "vikunja-write", "vikunja-clerk", "zammad-write", "zammad-clerk",
    "youtrack-write", "semaphore-write", "vikunja-workstation", "vikunja-hermes",
    "vikunja-pepper", "vikunja-untrusted", "vikunja-jobs", "vikunja-inbox",
    "vikunja-openhands", "vikunja-triage", "vikunja-nightly", "vikunja-windows",
    "vikunja-acceptance", "vikunja-duet", "zammad-duet",
]


IDENTITY_VARS = yaml.safe_load(IDENTITY_DEFAULTS.read_text(encoding="utf-8"))
APP_AGENT_DEFAULTS = yaml.safe_load(
    (REPO_ROOT / "roles/llm_router/defaults/main/81-app-agents.yml").read_text(encoding="utf-8")
)
EXTRA_TIERS = NativeEnvironment().from_string(
    IDENTITY_VARS["openbao_agent_tier_reader_extra_tiers"]
).render(llm_router_slack_clerk_app_tiers=APP_AGENT_DEFAULTS["llm_router_slack_clerk_app_tiers"])


def _reader_domains(logins):
    return NativeEnvironment().from_string(IDENTITY_VARS["openbao_app_agent_tier_reader_domains"]).render(
        agent_callers_app_logins=logins, openbao_agent_tier_reader_extra_tiers=EXTRA_TIERS,
    )


def _reader(tier):
    return {"name": f"app-agent-{tier}", "tier": tier, "path": tier}


def test_reader_domains_derive_from_the_shared_app_login_rows():
    readers = _reader_domains(APP_LOGINS["agent_callers_app_logins"])

    assert EXTRA_TIERS == ["slack-clerk-read", "slack-clerk-post"]
    assert readers == (
        [_reader(row["tier"]) for row in APP_LOGINS["agent_callers_app_logins"]]
        + [_reader(tier) for tier in EXTRA_TIERS]
    )
    # Every name the hand list carried stays the same, so no live domain moves.
    assert {f"app-agent-{tier}" for tier in HAND_LISTED_READERS} <= {reader["name"] for reader in readers}
    # Every app_logins caller (duet) gets a reader in each app that has not opted it out
    # (YouTrack and Semaphore opt it out).
    assert [r["name"] for r in readers if r["name"].endswith("-duet")] == [
        "app-agent-vikunja-duet", "app-agent-zammad-duet",
    ]
    # A scoped run that loads no registry keeps only the tiers no app login carries.
    assert _reader_domains([]) == [_reader(tier) for tier in EXTRA_TIERS]


def test_each_reader_domain_reads_its_tier_leaf_and_is_optional():
    readers = _reader_domains(APP_LOGINS["agent_callers_app_logins"])
    roster = yaml.safe_load(ROSTER_DEFAULTS.read_text(encoding="utf-8"))
    domains = NativeEnvironment().from_string(roster["openbao_secrets_domains"]).render(
        _openbao_secrets_static_domains=_static_domains(),
        openbao_app_agent_tier_reader_domains=readers,
        openbao_agent_tier_mount="agent-tier",
    )
    by_name = {domain["name"]: domain for domain in domains}
    optional = NativeEnvironment().from_string(roster["openbao_secrets_optional_domains"]).render(
        _openbao_secrets_static_optional_domains=[],
        openbao_app_agent_tier_reader_domains=readers,
    )

    for reader in readers:
        assert by_name[reader["name"]] == {
            "name": reader["name"],
            "paths": [{"mount": "agent-tier", "path": reader["path"], "optional": True}],
        }
    assert optional == [reader["name"] for reader in readers]


def test_an_app_logins_caller_without_a_gateway_key_gets_no_gateway_leaf():
    # duet's registry shape: trusted, interactive, no gateway key, a login in every app.
    registry = {
        "example-duet": {
            "trust_tier": "trusted", "consumer_class": "interactive", "gateway_key": False, "app_logins": True,
        }
    }

    assert _gateway_key_fields({}, registry) == {}
    assert "agentgateway-agent-keys" not in {domain["name"] for domain in _render_domains({}, registry)}
    assert "example-duet" not in {domain["name"] for domain in _render_domains({}, registry)}
