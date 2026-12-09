"""Mapped Hermes component runs fetch only their shared domains and host identities.

Every unmapped tag, skip selection, or play that includes a non-Hermes host keeps the full
domain list.
"""

from pathlib import Path

import pytest
import yaml
from jinja2 import StrictUndefined
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).resolve().parents[2]
DIRECTORY = ROOT / "inventory/group_vars/all/openbao_secrets"
SITE = ROOT / "playbooks/site.yml"
ROSTER = yaml.safe_load((DIRECTORY / "11-roster-domains.yml").read_text(encoding="utf-8"))
IDENTITIES = yaml.safe_load((DIRECTORY / "10-domains-identities.yml").read_text(encoding="utf-8"))
FLEET = yaml.safe_load((DIRECTORY / "10-domains.yml").read_text(encoding="utf-8"))
SEED = yaml.safe_load((DIRECTORY / "00-seed-vars.yml").read_text(encoding="utf-8"))
APP_LOGINS = yaml.safe_load((ROOT / "tests/fixtures/agent_app_logins.yml").read_text(encoding="utf-8"))
APP_AGENT_DEFAULTS = yaml.safe_load(
    (ROOT / "roles/llm_router/defaults/main/81-app-agents.yml").read_text(encoding="utf-8")
)
AGENTS = {
    "hermes-x": {"container": "hermes-x", "owns": []},
    "mcp-owner": {"owns": ["github"]},
    "pepper": {"owns": []},
}
HERMES = "hermes_agent_group"
NOT_READ_BY_CRONS = [
    "apps", "ai-public", "ai-runner", "clickhouse", "clickhouse-wall", "llm-router-agent-keys",
    "agentgateway-agent-keys", "app-agent-vikunja-read", "app-agent-vikunja-write",
    "app-agent-vikunja-clerk",
    "app-agent-zammad-write", "mcp-owner",
]


def _env():
    env = NativeEnvironment(undefined=StrictUndefined)
    env.filters.update(difference=lambda a, b: [x for x in a if x not in set(b)], bool=bool)
    env.filters["intersect"] = lambda a, b: [x for x in a if x in set(b)]
    return env


def _render(name, context):
    return _env().from_string(ROSTER[name]).render(context)


def _agent_extra_paths():
    template = ROSTER["openbao_secrets_agent_extra_paths"]["pepper"]
    return {
        "pepper": _env().from_string(template).render(
            openbao_secrets_youtrack_url_path=ROSTER["openbao_secrets_youtrack_url_path"],
            openbao_secrets_kv_mount=SEED["openbao_secrets_kv_mount"],
        )
    }


AGENT_EXTRA_PATHS = _agent_extra_paths()


def _hermes_slack_config_path():
    template = ROSTER["openbao_secrets_agent_extra_paths"]["hermes"]
    return _env().from_string(template).render()


def _rendered_domains(play, run_tags, skip_tags=(), agents=None, extra_paths=None):
    """Play is a list of (host, Hermes identity or None, group)."""
    agents = AGENTS if agents is None else agents
    extra_paths = AGENT_EXTRA_PATHS if extra_paths is None else extra_paths
    hostvars = {host: ({"hermes_agent_identity": identity} if identity else {})
                for host, identity, _ in play}
    groups = {}
    for host, _, group in play:
        groups.setdefault(group, []).append(host)
    context = dict(
        _openbao_secrets_static_domains=(FLEET["_openbao_secrets_static_domains_fleet"]
                                         + IDENTITIES["_openbao_secrets_static_domains_identities"]),
        openbao_app_agent_tier_reader_domains=_env().from_string(
            IDENTITIES["openbao_app_agent_tier_reader_domains"]
        ).render(
            APP_LOGINS,
            openbao_agent_tier_reader_extra_tiers=_env().from_string(
                IDENTITIES["openbao_agent_tier_reader_extra_tiers"]
            ).render(llm_router_slack_clerk_app_tiers=APP_AGENT_DEFAULTS["llm_router_slack_clerk_app_tiers"]),
        ),
        openbao_agent_tier_mount=SEED["openbao_agent_tier_mount"],
        openbao_secrets_agent_extra_paths=extra_paths,
        ai_agents=agents,
        ai_agent_owner={slug: name for name, agent in agents.items()
                        for slug in agent.get("owns", [])},
        ai_agent_gateway_key_fields={
            name: f"{name.replace('-', '_')}_agentgateway_key" for name in agents
        },
        ansible_play_hosts_all=[host for host, _, _ in play], hostvars=hostvars, groups=groups,
        ansible_run_tags=list(run_tags), ansible_skip_tags=list(skip_tags),
    )
    context["openbao_secrets_agent_runtime_selected"] = _render(
        "openbao_secrets_agent_runtime_selected", context
    )
    context["openbao_secrets_hermes_tag_domains"] = ROSTER["openbao_secrets_hermes_tag_domains"]
    context["openbao_secrets_hermes_scoped_domains"] = _render(
        "openbao_secrets_hermes_scoped_domains", context
    )
    return _render("openbao_secrets_domains", context)


def _domains(play, run_tags, skip_tags=()):
    return [domain["name"] for domain in _rendered_domains(play, run_tags, skip_tags)]


def _hermes(identity):
    return (identity, identity, HERMES)


CRONS = ["hermes_crons"]


@pytest.mark.parametrize("play,kept", [
    ([_hermes("hermes-x")], {"hermes-x", "local-llm"}),
    ([_hermes("hermes")], {"hermes", "local-llm"}),
    ([_hermes("hermes-private")], {"hermes-private", "local-llm"}),
    ([_hermes("donna")], {"donna", "local-llm"}),
    ([_hermes("hermes"), _hermes("donna")], {"hermes", "donna", "local-llm"}),
])
def test_crons_only_run_keeps_each_host_identity_domain_and_local_llm(play, kept):
    domains = _domains(play, CRONS)

    assert set(domains) == kept
    assert not set(NOT_READ_BY_CRONS) & set(domains)


def test_crons_only_run_keeps_the_extra_path_domain_only_when_its_runtime_is_selected():
    play = [_hermes("pepper")]
    domains = _domains(play, CRONS)
    pepper = next(domain for domain in _rendered_domains(play, CRONS) if domain["name"] == "pepper")

    assert set(domains) == {"pepper", "local-llm"}
    assert pepper["paths"] == AGENT_EXTRA_PATHS["pepper"]
    assert "pepper" not in _domains(play, ["tags_required"])


def test_pepper_grafana_cloud_secret_is_declared_by_named_sections_only():
    paths = AGENT_EXTRA_PATHS["pepper"]
    grafana = [path for path in paths if path.get("service") == "grafana-cloud"]

    assert grafana == [{
        "zone": "ext-saas",
        "service": "grafana-cloud",
        "instance": "main",
        "access": "rw",
    }]
    assert not any("path" in path or "mount" in path for path in grafana)


def test_pepper_extra_paths_do_not_include_youtrack_secrets():
    paths = AGENT_EXTRA_PATHS["pepper"]

    assert not any(path.get("service") == "youtrack" for path in paths if isinstance(path, dict))
    assert ROSTER["openbao_secrets_youtrack_url_path"] not in paths


def test_hermes_slack_status_config_uses_named_sections_without_a_literal_kv_path():
    extra_paths = _hermes_slack_config_path()
    config_leaf = {"config": True, "service": "slack", "instance": "hermes"}
    domain = next(
        domain for domain in _rendered_domains(
            [_hermes("hermes")], CRONS, extra_paths={"hermes": extra_paths}
        )
        if domain["name"] == "hermes"
    )
    rendered_values = [value for path in extra_paths for value in path.values()]

    assert extra_paths == [config_leaf]
    assert config_leaf in domain["paths"]
    assert all("/" not in value for value in rendered_values if isinstance(value, str))


def test_extra_paths_extend_any_roster_identity_domain_and_leave_other_paths_standard():
    agents = {
        "fixture-extra": {"owns": []},
        "fixture-standard": {"container": "fixture-standard", "owns": ["github"]},
    }
    extra_paths = {"fixture-extra": [{"path": "apps/fixture-extra-data"}]}
    domains = _rendered_domains(
        [_hermes("fixture-extra")], ["all"], agents=agents, extra_paths=extra_paths
    )
    by_name = {domain["name"]: domain for domain in domains}

    assert by_name["fixture-extra"] == {
        "name": "fixture-extra",
        "paths": ["apps/fixture-extra", {"path": "apps/fixture-extra-data"}],
        "required": True,
    }
    assert by_name["fixture-standard"] == {
        "name": "fixture-standard",
        "paths": [
            {"path": "ai/fixture-standard", "optional": True},
            "apps/fixture-standard",
            {"path": "apps/fixture-standard-gw", "optional": True},
            "ai/mcp/github",
        ],
        "required": True,
    }
    assert "apps/fixture-extra" not in by_name["llm-router-agent-keys"]["paths"]
    without_runtime = _rendered_domains(
        [_hermes("fixture-extra")], ["tags_required"], agents=agents, extra_paths=extra_paths
    )
    assert "fixture-extra" not in {domain["name"] for domain in without_runtime}

    groups = _render("openbao_secrets_domain_groups", {
        "ai_agents": agents,
        "openbao_secrets_agent_extra_paths": extra_paths,
    })
    assert groups["fixture-extra"] == ["hermes_agent_group"]
    assert groups["fixture-standard"] == ["llm_router_group", "hermes_agent_group"]


def test_profiles_env_run_keeps_apps_local_llm_and_each_host_identity_domain():
    assert set(_domains([_hermes("hermes-x")], ["hermes_profiles_env"])) == {
        "apps", "hermes-x", "local-llm",
    }


def test_combined_mapped_tags_keep_the_union_and_each_host_identity_domain():
    assert set(_domains([_hermes("hermes-x")], ["hermes_crons", "hermes_profiles_env"])) == {
        "apps", "hermes-x", "local-llm",
    }


def test_the_tags_template_refusal_tag_does_not_widen_a_mapped_run():
    play = [_hermes("hermes-x")]

    assert _domains(play, ["tags_required", "hermes_profiles_env"]) == _domains(play, ["hermes_profiles_env"])
    assert _domains(play, ["tags_required", "hermes_crons"]) == _domains(play, CRONS)


@pytest.mark.parametrize("run_tags,skip_tags", [
    (["all"], []),
    (["tagged"], []),
    (["hermes_agent"], []),
    (["hermes_crons", "hermes_units_gateways"], []),
    (["hermes_profiles_env", "some_unmapped_tag"], []),
    (["hermes_profiles_env"], ["hermes_crons"]),
    (["hermes_crons"], ["hermes_patches"]),
    ([], []),
    (["tags_required"], []),
])
def test_unmapped_or_skipped_selections_keep_every_domain(run_tags, skip_tags):
    play = [_hermes("hermes-x")]
    full = _domains(play, ["all"])

    assert set(NOT_READ_BY_CRONS) <= set(full)
    assert _domains(play, run_tags, skip_tags) == full


def test_a_play_with_a_non_hermes_host_keeps_every_domain():
    play = [_hermes("hermes-x"), ("llm-router-1", None, "llm_router_group")]

    assert _domains(play, CRONS) == _domains(play, ["all"])
    assert set(NOT_READ_BY_CRONS) <= set(_domains(play, CRONS))


def test_site_skips_the_caller_registry_for_a_crons_only_run():
    site = yaml.safe_load(SITE.read_text(encoding="utf-8"))
    prefetch = next(play for play in site if play.get("name") == "Pre-fetch resource-domain secrets from OpenBao")
    task = next(item for item in prefetch["pre_tasks"] if item.get("name") == "Load the harness caller registry")

    assert task["when"] == (
        "not (openbao_secrets_hermes_scoped_domains | default([]) | length > 0 "
        "and ansible_run_tags | default([]) | difference(['tags_required']) | sort == ['hermes_crons'])"
    )
