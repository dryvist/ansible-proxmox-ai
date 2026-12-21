"""A job's run-specific tail comes after the stable prompt and the shared footers."""

import re
from pathlib import Path

import yaml
from jinja2 import Environment

from _role_files import direct_plan_var

ROLE = Path(__file__).resolve().parents[2] / "roles" / "hermes_agent"
# The shared contract, then the default (silent) delivery footer.
FOOTERS = "hermes-direct-cron-contract.md\n\nhermes-direct-cron-delivery-silent.md"


def _assemble(item: dict) -> str:
    expression = direct_plan_var(ROLE, "hermes_agent_direct_prompt_text")
    environment = Environment(autoescape=False)
    environment.filters["bool"] = bool
    environment.filters["regex_replace"] = lambda value, pattern, replacement="": re.sub(
        pattern, replacement, value
    )
    environment.globals["lookup"] = lambda source, name, **kwargs: (
        "STABLE PROMPT" if source == "vars" else name.rsplit("/", 1)[-1]
    )
    return environment.from_string(expression).render(
        item=item, hermes_agent_direct_deliver="slack:C0EXAMPLE", hermes_agent_prompts_path="/prompts"
    )


def test_the_tail_is_last_and_the_prefix_is_shared() -> None:
    first = _assemble({"prompt_var": "p", "prompt_tail": "REPORT: one"})
    second = _assemble({"prompt_var": "p", "prompt_tail": "REPORT: two"})
    assert first == f"STABLE PROMPT\n\n{FOOTERS}\n\nREPORT: one"
    assert first.removesuffix("one") == second.removesuffix("two")


def test_a_job_without_a_tail_is_unchanged() -> None:
    assert _assemble({"prompt_var": "p"}) == f"STABLE PROMPT\n\n{FOOTERS}"
