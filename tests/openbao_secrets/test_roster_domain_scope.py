"""Roster domains are fetched only by the plays whose hosts read them."""

from pathlib import Path

import yaml
from jinja2.nativetypes import NativeEnvironment

REPO_ROOT = Path(__file__).resolve().parents[2]
ROSTER_DEFAULTS = REPO_ROOT / "inventory/group_vars/all/openbao_secrets/11-roster-domains.yml"
EXTRA_PATH_IDENTITIES = REPO_ROOT / "inventory/group_vars/all/openbao_secrets/12-extra-path-identities.yml"
SITE = REPO_ROOT / "playbooks/site.yml"
ROSTER = {"hermes-x": {"container": "hermes-x", "owns": []}, "ci-fixer": {"owns": []}}
HOSTVARS = {
    "hermes-x": {"group_names": ["hermes_agent_group", "managed_secrets_group"]},
    "llm-router-1": {"group_names": ["llm_router_group", "managed_secrets_group"]},
    "clickhouse": {"group_names": ["clickhouse_group", "managed_secrets_group"]},
}


def _environment():
    environment = NativeEnvironment()
    environment.filters["extract"] = lambda key, container, attribute: container[key][attribute]
    environment.filters["flatten"] = lambda lists: [item for sub in lists for item in sub]
    environment.filters["unique"] = lambda items: list(dict.fromkeys(items))
    environment.filters["bool"] = bool
    return environment


def _extra_path_identities(ai_agents, extra_paths):
    helper = yaml.safe_load(EXTRA_PATH_IDENTITIES.read_text(encoding="utf-8"))
    expression = helper["openbao_secrets_extra_path_identities"]
    return _environment().from_string(expression).render(
        ai_agents=ai_agents,
        openbao_secrets_agent_extra_paths=extra_paths,
    )


def _domain_groups(ai_agents, extra_paths=None):
    extra_paths = extra_paths or {}
    roster = yaml.safe_load(ROSTER_DEFAULTS.read_text(encoding="utf-8"))
    return _environment().from_string(roster["openbao_secrets_domain_groups"]).render(
        ai_agents=ai_agents,
        openbao_secrets_agent_extra_paths=extra_paths,
        openbao_secrets_extra_path_identities=_extra_path_identities(ai_agents, extra_paths),
    )


def _active_groups(play_hosts):
    prefetch = next(play for play in yaml.safe_load(SITE.read_text(encoding="utf-8"))
                    if play.get("name") == "Pre-fetch resource-domain secrets from OpenBao")
    fetch = next(task for task in prefetch["tasks"]
                 if task.get("ansible.builtin.include_role", {}).get("name") == "dryvist.homelab.openbao_secrets")
    expression = fetch["vars"]["openbao_secrets_active_groups"]
    return _environment().from_string(expression).render(ansible_play_hosts_all=play_hosts, hostvars=HOSTVARS)


def _selected(domain_names, domain_groups, active_groups):
    # dryvist.homelab.openbao_secrets narrow_domains.yml: a domain with consumer
    # groups is kept only when one is active; a domain with none is always kept.
    return [name for name in domain_names
            if not domain_groups.get(name) or set(domain_groups[name]) & set(active_groups)]


def test_hermes_agent_only_play_resolves_without_container_less_roster_domains():
    selected = _selected(["apps", *ROSTER], _domain_groups(ROSTER), _active_groups(["hermes-x"]))

    assert "hermes-x" in selected
    assert "apps" in selected
    assert "ci-fixer" not in selected


def _domains(ai_agents, *, extra_paths=None, play_hosts=(), hostvars=None, runtime_selected=False):
    extra_paths = extra_paths or {}
    roster = yaml.safe_load(ROSTER_DEFAULTS.read_text(encoding="utf-8"))
    return _environment().from_string(roster["openbao_secrets_domains"]).render(
        _openbao_secrets_static_domains=[],
        ai_agents=ai_agents,
        ai_agent_owner={},
        ai_agent_gateway_key_fields={
            name: f"{name.replace('-', '_')}_agentgateway_key" for name in ai_agents
        },
        openbao_secrets_agent_extra_paths=extra_paths,
        openbao_secrets_extra_path_identities=_extra_path_identities(ai_agents, extra_paths),
        openbao_secrets_agent_runtime_selected=runtime_selected,
        ansible_play_hosts_all=play_hosts,
        hostvars=hostvars or {},
    )


def test_roster_secret_paths_are_scoped_to_the_matching_runtime_domain():
    notion_path = {
        "zone": "ext-saas",
        "service": "notion",
        "instance": "example-agent",
        "access": "ro",
    }
    roster = {
        "example-agent": {
            "container": "example-agent-container",
            "owns": [],
            "secret_paths": [notion_path],
        },
        "other-agent": {"container": "other-agent-container", "owns": []},
    }
    domains = _domains(
        roster,
        play_hosts=["example-agent", "other-agent"],
        hostvars={
            "example-agent": {"hermes_agent_identity": "example-agent"},
            "other-agent": {"hermes_agent_identity": "other-agent"},
        },
        runtime_selected=True,
    )
    by_name = {domain["name"]: domain for domain in domains}

    assert by_name["example-agent"]["paths"].count(notion_path) == 1
    assert not any(
        isinstance(path, dict) and path.get("service") == "notion"
        for path in by_name["other-agent"]["paths"]
    )


def _domain_names(ai_agents):
    return [domain["name"] for domain in _domains(ai_agents)]


def test_router_play_requires_guest_backed_and_owning_roster_domains_only():
    roster = {**ROSTER, "mcp-owner": {"owns": ["github"]}}
    selected = _selected(_domain_names(roster), _domain_groups(roster), _active_groups(["llm-router-1"]))

    assert "hermes-x" in selected
    assert "mcp-owner" in selected
    # An empty-owns, container-less agent's leaf rides the reader domain; it needs no login of its own.
    assert "ci-fixer" not in selected
    assert "llm-router-agent-keys" in selected


def test_only_roster_domains_are_group_scoped():
    groups = _domain_groups(ROSTER)

    assert "llm_router_group" in groups["ci-fixer"]
    assert "hermes_agent_group" not in groups["ci-fixer"]
    assert "hermes_agent_group" in groups["hermes-x"]
    assert "apps" not in groups
    assert _domain_groups({}) == {"clickhouse-wall": ["clickhouse_group"]}


def test_clickhouse_wall_domain_is_optional_until_its_approle_is_applied():
    static_optional = yaml.safe_load(
        (REPO_ROOT / "inventory/group_vars/all/openbao_secrets/10-domains.yml").read_text(encoding="utf-8")
    )["_openbao_secrets_static_optional_domains"]

    assert "clickhouse-wall" in static_optional


def test_clickhouse_wall_domain_is_fetched_only_by_the_clickhouse_play():
    names = ["apps", "clickhouse", "clickhouse-wall"]
    groups = _domain_groups(ROSTER)

    router_play = _selected(names, groups, _active_groups(["llm-router-1"]))
    clickhouse_play = _selected(names, groups, _active_groups(["clickhouse"]))

    assert "clickhouse-wall" not in router_play
    assert "clickhouse" in router_play
    assert "clickhouse-wall" in clickhouse_play


def test_extra_path_identity_outside_roster_gets_its_selected_runtime_domain():
    identity = "fixture-iso"
    domains = _domains(
        {},
        extra_paths={identity: [{"path": "apps/fixture-iso-data"}]},
        play_hosts=["fixture-runtime"],
        hostvars={"fixture-runtime": {"hermes_agent_identity": identity}},
        runtime_selected=True,
    )

    domain = next(domain for domain in domains if domain["name"] == identity)
    assert domain["paths"] == ["apps/fixture-iso", {"path": "apps/fixture-iso-data"}]
    assert domain["required"] is True


def test_extra_path_identity_outside_roster_needs_a_matching_runtime_host():
    domains = _domains(
        {},
        extra_paths={"fixture-iso": []},
        play_hosts=["fixture-runtime"],
        hostvars={"fixture-runtime": {"hermes_agent_identity": "fixture-other"}},
        runtime_selected=True,
    )

    assert "fixture-iso" not in [domain["name"] for domain in domains]


def test_extra_path_identity_outside_roster_needs_runtime_selection():
    domains = _domains(
        {},
        extra_paths={"fixture-iso": []},
        play_hosts=["fixture-runtime"],
        hostvars={"fixture-runtime": {"hermes_agent_identity": "fixture-iso"}},
        runtime_selected=False,
    )

    assert "fixture-iso" not in [domain["name"] for domain in domains]


def test_extra_path_identity_outside_roster_is_excluded_from_router_and_gateway_paths():
    identity = "fixture-iso"
    domains = _domains(
        ROSTER,
        extra_paths={identity: []},
        play_hosts=["fixture-runtime"],
        hostvars={"fixture-runtime": {"hermes_agent_identity": identity}},
        runtime_selected=True,
    )
    domains_by_name = {domain["name"]: domain for domain in domains}

    router_paths = domains_by_name["llm-router-agent-keys"]["paths"]
    assert all(identity not in path for path in router_paths)
    gateway_paths = domains_by_name["agentgateway-agent-keys"]["paths"]
    assert all(identity not in path["path"] for path in gateway_paths)


def test_extra_path_identity_outside_roster_uses_only_hermes_group():
    groups = _domain_groups({}, extra_paths={"fixture-iso": []})

    assert groups["fixture-iso"] == ["hermes_agent_group"]
