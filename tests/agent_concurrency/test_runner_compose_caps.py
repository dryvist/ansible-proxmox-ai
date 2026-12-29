"""Agent worker caps render from the one shared concurrency setting."""

from pathlib import Path

import jinja2
import yaml
from ansible.plugins.filter.core import to_bool
from jinja2 import meta

from _group_vars import load_group_vars_all


REPO_ROOT = Path(__file__).resolve().parents[2]
ALL_VARS = load_group_vars_all()
AGENT_CAP = int(ALL_VARS["ai_agent_default_concurrency"])


def _render_compose(role: str) -> dict:
    template_path = REPO_ROOT / "roles" / role / "templates/docker-compose.yml.j2"
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(template_path.parent),
        undefined=jinja2.StrictUndefined,
        autoescape=False,
    )
    env.filters["bool"] = to_bool
    source = template_path.read_text()
    names = meta.find_undeclared_variables(env.parse(source))
    for included in meta.find_referenced_templates(env.parse(source)):
        included_source = env.loader.get_source(env, included)[0]
        names.update(meta.find_undeclared_variables(env.parse(included_source)))
    context = {name: "fixture" for name in names}
    context["ai_agent_default_concurrency"] = AGENT_CAP
    if role == "dify_docker":
        context.update(
            dify_docker_celery_worker_amount=AGENT_CAP,
            dify_docker_redis_appendonly=True,
            dify_docker_workflow_schedule_poller_enabled=True,
            dify_docker_trigger_provider_refresh_enabled=True,
        )
    return yaml.safe_load(env.from_string(source).render(**context))


def test_dify_worker_pool_uses_the_shared_fixed_cap() -> None:
    compose = _render_compose("dify_docker")
    worker_env = compose["services"]["worker"]["environment"]

    assert AGENT_CAP == 8
    assert worker_env["CELERY_WORKER_AMOUNT"] == str(AGENT_CAP)
    assert worker_env["CELERY_AUTO_SCALE"] == "false"
    assert worker_env["GRAPH_ENGINE_MAX_WORKERS"] == str(AGENT_CAP)
