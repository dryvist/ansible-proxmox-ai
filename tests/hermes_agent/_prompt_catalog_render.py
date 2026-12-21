"""Run the role's prompt tasks on localhost and return rendered prompt text."""

import json
import os
from pathlib import Path
import subprocess

import yaml

from _prompt_catalog import prompt_bodies
from _role_files import direct_plan_var, role_defaults

ROOT = Path(__file__).resolve().parents[2]
ROLE = ROOT / "roles/hermes_agent"


def _direct_job_kind(job):
    """Classify a direct job by the content the renderer is responsible for."""
    if any(key in job for key in ("prompt_var", "prompt_file", "prompt_files", "prompt_tail")):
        return "prompt"
    if job.get("script"):
        return "script"
    return "retired"


def raw_defaults(role=ROLE):
    merged = {}
    for file in sorted((role / "defaults/main").glob("*.yml")):
        merged.update(yaml.safe_load(file.read_text()) or {})
    return merged


def render_catalog_content(tmp_path, catalog_path, *, role=ROLE, identity="fixture", overrides=None,
                           include_parts=False, tags=None):
    defaults = raw_defaults(role)
    literal = role_defaults(role)
    keys = list(defaults["hermes_agent_catalog_prompt_sources"])
    tasks = yaml.safe_load((role / "tasks/prompt_catalog.yml").read_text())
    loaders = [task for task in tasks if "ansible.builtin.set_fact" in task
               and "hermes_agent_prompts_path" not in task["ansible.builtin.set_fact"]
               and "{{ item.item.key }}" not in task["ansible.builtin.set_fact"]]
    direct = {"name": "Render one cron body", "no_log": True,
              "ansible.builtin.set_fact": {
                  "hermes_agent_direct_prompt": direct_plan_var(role, "hermes_agent_direct_prompt_text")},
              "vars": {"hermes_agent_direct_prompt_paths":
                       direct_plan_var(role, "hermes_agent_direct_prompt_paths")}}
    (tmp_path / "direct.yml").write_text(yaml.safe_dump([
        direct,
        {"name": "Keep rendered cron body", "ansible.builtin.set_fact": {
            "cron_bodies": "{{ cron_bodies + [hermes_agent_direct_prompt] }}"},
         "no_log": True},
    ]))
    jobs = []
    for job in literal["hermes_agent_direct_cron_jobs"]:
        kind = _direct_job_kind(job)
        if kind == "retired":
            assert job["enabled"] is False  # retired placeholders have no body
            continue
        if kind == "script":
            continue
        jobs.append({"name": str(len(jobs)), **{
            key: value for key, value in job.items()
            if key in ("prompt_var", "prompt_file", "prompt_files", "prompt_tail",
                       "channel_when_healthy", "report_every_run")}})
    if include_parts:
        stats_job = next(j for j in jobs if j.get("prompt_var") == "hermes_agent_llm_stats_hourly_cron_prompt")
        jobs.append({"name": "parts",
                     "report_every_run": stats_job.get("report_every_run", False),
                     **defaults["hermes_agent_catalog_prompt_sources"][
                         "hermes_agent_llm_stats_hourly_cron_prompt"]})
    context = {
        **defaults, "hermes_agent_prompts_path": str(catalog_path),
        "hermes_agent_id": identity, "hermes_agent_display_name": identity,
        "hermes_agent_wiki_path": "/fixture/wiki", "hermes_agent_hermes_home": "/fixture/home",
        "hermes_agent_dashboard_port": 8123, "hermes_agent_model_base_url": "https://model.example.test",
        "hermes_agent_app_seeding_endpoints": "fixture app endpoints",
        "hermes_agent_daily_status_endpoints": "fixture status endpoints",
        "hermes_agent_service_pulse_endpoints": "fixture pulse endpoints",
        "hermes_agent_service_pulse_hindsight_endpoint": "fixture memory endpoint",
        "hermes_agent_memory_provider": "hindsight",
        "hermes_agent_direct_deliver": "slack:fixture", "cron_bodies": [], "prompt_values": {},
        **(overrides or {}),
    }
    context.update({
        key: prompt_bodies(defaults)[key]
        for key, source in defaults["hermes_agent_catalog_prompt_sources"].items()
        if source.get("prompt_file", "").startswith("agents/")
    })
    for task in loaders:
        task["no_log"] = True
    (tmp_path / "loaders.yml").write_text(yaml.safe_dump(loaders, sort_keys=False))
    entry = next(task for task in yaml.safe_load((role / "tasks/main.yml").read_text())
                 if task.get("ansible.builtin.import_tasks") == "prompt_catalog.yml")
    entry["ansible.builtin.import_tasks"] = str(tmp_path / "loaders.yml")
    tasks = [
        {"name": "Keep each resolved prompt", "ansible.builtin.set_fact": {
            "prompt_values": "{{ prompt_values | combine({item: lookup('vars', item)}) }}"},
         "loop": list(keys), "no_log": True},
        {"name": "Render every cron body", "ansible.builtin.include_tasks": {
            "file": str(tmp_path / "direct.yml"), "apply": {"tags": [tags or "all"]}},
         "loop": jobs, "loop_control": {"label": "{{ item.name }}"}},
    ]
    if tags:
        tasks.append({"name": "Render the enabled GitHub webhook configuration",
                      "ansible.builtin.set_fact": {
                          "webhook_config": "{{ lookup('ansible.builtin.template', '"
                          + str(role / "templates/config-webhook.yaml.j2") + "') | from_yaml }}"},
                      "vars": {"_webhook_on": True, "_slack_on": False,
                               "hermes_agent_webhook_port": 8644,
                               "hermes_agent_github_route_private_enabled": True,
                               "hermes_agent_github_route_bot_login": "example-bot[bot]"},
                      "no_log": True})
        tasks.append({"name": "Check the catalog prompt in the rendered route",
                      "ansible.builtin.assert": {"that": [
                          "webhook_config.webhook.extra.routes[hermes_agent_github_route_private_name]"
                          ".prompt == prompt_values.hermes_agent_github_route_prompt"]},
                      "no_log": True})
    tasks += [
        {"name": "Save rendered prompts", "ansible.builtin.copy": {
            "content": "{{ {'prompts': prompt_values, 'crons': cron_bodies} | to_json }}",
            "dest": str(tmp_path / "rendered-prompts.json"), "mode": "0600"}},
    ]
    if tags:
        for task in tasks:
            task["tags"] = [tags]
    play = [{"name": "Render prompt catalog", "hosts": "localhost", "gather_facts": False,
             "vars": context, "tasks": [entry, *tasks]}]
    (tmp_path / "play.yml").write_text(yaml.safe_dump(play, sort_keys=False))
    result = subprocess.run(
        ["ansible-playbook", "-i", "localhost,", "-c", "local", str(tmp_path / "play.yml"),
         *(["--tags", tags] if tags else [])],
        cwd=ROOT, capture_output=True, text=True, timeout=180,
        env={**os.environ, "ANSIBLE_LOCAL_TEMP": str(tmp_path / "ansible-local")},
    )
    assert result.returncode == 0, result.stdout + result.stderr
    return json.loads((tmp_path / "rendered-prompts.json").read_text())
