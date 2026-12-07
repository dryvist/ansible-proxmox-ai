"""The Pepper release watch is scheduled with its catalog prompt and status delivery."""

from pathlib import Path

import yaml

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"


def test_pepper_release_watch_job_is_wired_with_research_tools_and_status_delivery() -> None:
    job_defaults = yaml.safe_load(
        (ROLE / "defaults/main/147b-pepper-release-watch.yml").read_text()
    )
    (job,) = job_defaults["hermes_agent_direct_cron_jobs_pepper_release_watch"]
    catalog_sources = yaml.safe_load(
        (ROLE / "defaults/main/39-catalog-prompt-sources.yml").read_text()
    )["hermes_agent_catalog_prompt_sources"]
    research = yaml.safe_load(
        (ROLE / "defaults/main/168-pepper-research.yml").read_text()
    )
    cron_jobs = yaml.safe_load(
        (ROLE / "defaults/main/43-direct-cron-jobs-core.yml").read_text()
    )["hermes_agent_direct_cron_jobs"]

    assert "hermes_agent_direct_cron_jobs_pepper_release_watch" in cron_jobs
    assert job["name"] == "{{ hermes_agent_pepper_release_watch_cron_name }}"
    assert (
        job_defaults["hermes_agent_pepper_release_watch_cron_name"]
        == "pepper-release-watch"
    )
    assert job["schedule"] == "{{ hermes_agent_pepper_release_watch_cron_schedule }}"
    assert job["identities"] == ["pepper"]
    assert job["enabled_toolsets"] == "{{ hermes_agent_pepper_research_toolsets }}"
    assert "kanban" in research["hermes_agent_pepper_research_toolsets"]
    assert job["deliver"] == "slack:{{ hermes_agent_slack_status_channel }}"
    assert job["prompt_var"] in catalog_sources
    source = catalog_sources[job["prompt_var"]]
    assert source["prompt_file"] == "hermes-pepper-release-watch.md"
    assert source["template_vars"] == {
        "hermes_agent_wiki_path": "{{ hermes_agent_wiki_path }}"
    }

    minute = job_defaults["hermes_agent_pepper_release_watch_cron_schedule"].split()[0]
    assert minute == "13"
    assert minute not in {"0", "15", "30", "45"}

    assert "hermes_agent_pepper_release_watch_enabled | bool" in job["enabled"]
    assert "hermes_agent_pepper_research_enabled | bool" in job["enabled"]
    assert "hermes_agent_slack_status_channel | length > 0" in job["enabled"]
    assert "hermes_agent_slack_bot_token | length > 0" in job["enabled"]
    assert "hermes_agent_slack_app_token | length > 0" in job["enabled"]
