"""Resolve current catalog prompts and render every cron through Ansible."""

import re

import pytest
import yaml

from _prompt_catalog import catalog_files, prompt_bodies
from _prompt_catalog_render import ROLE, _direct_job_kind, raw_defaults, render_catalog_content
from _role_files import role_defaults

PRIVATE = {
    "hermes_agent_voice_learn_cron_prompt",
    "hermes_agent_app_seeding_endpoints",
    "hermes_agent_daily_status_endpoints",
    "hermes_agent_service_pulse_endpoints",
}


def test_enabled_script_job_is_not_classified_as_retired():
    assert _direct_job_kind({"enabled": True, "script": "credential-canary.py"}) == "script"


def test_enabled_job_without_prompt_or_script_is_still_classified_as_retired():
    assert _direct_job_kind({"enabled": True}) == "retired"


def test_prompt_sources_resolve_to_nonempty_v1_catalog_bodies():
    defaults = raw_defaults()
    catalog = catalog_files(defaults["hermes_agent_prompts_flake_ref"])
    bodies = prompt_bodies(defaults)
    sources = defaults["hermes_agent_catalog_prompt_sources"]
    assert bodies.keys() == sources.keys()
    for key, source in sources.items():
        files = source.get("prompt_files", [source.get("prompt_file")])
        assert all(name in catalog for name in files), key
        assert bodies[key].strip(), key
    assert defaults["hermes_agent_prompts_flake_ref"] == (
        "git+https://github.com/jpe-ai-agents/ai-llm-prompts?ref=refs/tags/v1&shallow=1#auto-ai-agent"
    )


def test_defaults_hold_prompt_references_with_only_the_four_private_exceptions():
    found = set()

    def check(value, path):
        if isinstance(value, dict):
            for key, child in value.items():
                check(child, path + [key])
        elif isinstance(value, list):
            for child in value:
                check(child, path)
        elif isinstance(value, str):
            key = path[-1]
            prompt_key = key == "prompt" or key.endswith((
                "_prompt", "_exclusion_clause", "_ai_news_interests", "_kanban_summary"))
            if prompt_key or key in PRIVATE:
                if key in PRIVATE:
                    found.add(key)
                else:
                    assert re.fullmatch(r"\{\{.*\}\}", value, re.DOTALL), path

    for file in (ROLE / "defaults/main").glob("*.yml"):
        check(yaml.safe_load(file.read_text()) or {}, [file.name])
    assert found == PRIVATE


@pytest.mark.parametrize("identity", ["fixture", "alternate"])
@pytest.mark.parametrize("tags", [None, "hermes_profiles_env", "hermes_units_gateways"])
def test_every_rendered_cron_body_resolves_from_v1(tmp_path, identity, tags):
    defaults = raw_defaults()
    catalog = tmp_path / "catalog"
    catalog.mkdir()
    for name, text in catalog_files(defaults["hermes_agent_prompts_flake_ref"]).items():
        path = catalog / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    actual = render_catalog_content(tmp_path, catalog, identity=identity, include_parts=True, tags=tags)
    assert set(actual["prompts"]) == set(defaults["hermes_agent_catalog_prompt_sources"])
    assert all(isinstance(body, str) and body.strip() for body in actual["prompts"].values())
    jobs = [job for job in role_defaults(ROLE)["hermes_agent_direct_cron_jobs"]
            if any(key in job for key in ("prompt_var", "prompt_file", "prompt_files", "prompt_tail"))]
    stats = next(index for index, job in enumerate(jobs)
                 if job.get("prompt_var") == "hermes_agent_llm_stats_hourly_cron_prompt")
    assert len(actual["crons"]) == len(jobs) + 1
    assert all(isinstance(body, str) and body.strip() for body in actual["crons"])
    assert actual["crons"].pop() == actual["crons"][stats]
