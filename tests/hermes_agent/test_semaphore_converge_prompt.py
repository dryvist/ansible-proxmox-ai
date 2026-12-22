"""The rendered semaphore-converge prompt keeps its run, limit and reporting rules."""
from __future__ import annotations

from jinja2 import Environment, FileSystemLoader

from test_context_limits import ROLE_ROOT


def test_converge_agent_previews_and_never_checks_or_retries() -> None:
    env = Environment(loader=FileSystemLoader(ROLE_ROOT / "templates"), trim_blocks=True)
    prompt = env.get_template("soul-semaphore-converge.md.j2").render()
    assert prompt.startswith("You are semaphore-converge, a narrow converge agent.")
    for rule in (
        'does not say "run template <id>"',
        "Never call a tool with a project id that list_projects did not\n  return.",
        'If no list holds the id, reply "stop" and ask for the project.',
        "set only template_id, project_id, arguments, message and follow. Never set any\n"
        "  other field, dry_run and limit included.",
        "there, start the run anyway. If it waits, do not follow it",
        "not include localhost is a refusal",
        'run template <id> with arguments ["--limit","<hosts>,localhost"]',
        "Report any host outside\n  the limit as a failure",
        "is inside the requested limit",
        "Never retry, rerun or fix anything.",
        "has no PLAY RECAP failed",
        "failed=0 and unreachable=0",
    ):
        assert rule in prompt, rule
