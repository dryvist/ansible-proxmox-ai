"""Self-check for the runtime cron output-validity guard, executed as shipped.

The block below (patches_cron_output_validity.yml) is patched into upstream's
scheduler at converge, wrapping _cron_markup_guard's call the same way that
guard wraps the raw delivery content. Rendering and running it here means
these assertions exercise the real function, not a restatement of it — see
test_alert_routing_helper.py for the sibling pattern this follows.

Two live incidents motivate the checks: an anomaly-sweep cron posted its
entire "report" as the single word "Interesting", and a separate job posted
"Now let me check for new tickets since last run..." — a mid-reasoning
fragment, not a finished turn. Both exited success=True and were delivered as
normal completed runs.
"""

from __future__ import annotations

import json
import logging
import re
import types

from jinja2 import Environment

from conftest import _task


_ENV = Environment(autoescape=False)
_MARKER = "[ISSUES]"


def _is_cron_silence_response(text):
    """Stand-in for upstream's real matcher (gateway.response_filters,
    shared with the webhook lane). Only needs to prove THIS guard defers to
    whatever the real one says, not reproduce its bracketed/bracketless
    variant handling — that contract belongs to and is tested by upstream.
    """
    return text.strip().upper() in ("[SILENT]", "SILENT", "NO_REPLY", "NO REPLY")


def _load_guard(min_length=25, overrides=None, enabled=True):
    block = _task("Patch Hermes cron delivery with an output-validity guard")[
        "ansible.builtin.blockinfile"
    ]["block"]
    rendered = _ENV.from_string(block).render(
        hermes_agent_cron_output_validity_enabled=enabled,
        hermes_agent_cron_min_output_length=min_length,
        hermes_agent_cron_min_output_length_overrides=overrides or {},
    )
    mod = types.ModuleType("cron_output_validity")
    # _CRON_ISSUES_MARKER and _is_cron_silence_response are both defined
    # elsewhere in upstream's cron/scheduler.py, in scope by the time this
    # guard actually runs — provided directly here rather than re-rendering
    # the whole module, since only the names are the shared dependency.
    mod.__dict__.update(
        re=re,
        json=json,
        logger=logging.getLogger("test"),
        _CRON_ISSUES_MARKER=_MARKER,
        _is_cron_silence_response=_is_cron_silence_response,
    )
    exec(compile(rendered, "cron-output-validity", "exec"), mod.__dict__)  # noqa: S102
    return mod


JOB = {"id": "anomaly-hunt", "name": "anomaly-hunt"}


def test_a_complete_report_closing_with_the_mandated_attribution_is_delivered() -> None:
    """The prompt catalog REQUIRES every report to close with an attribution
    line ("— model: <id>"), which ends in a bare identifier carrying no
    terminal punctuation. A report that ALSO opens with a narration lead-in
    therefore satisfied both halves of the truncation heuristic and was
    failed — while being a finished report that complied with the prompt.

    Observed twice in production on splunk-triage, both on complete reports;
    one of them carried the hardware-error finding that opened a separate
    ticket. The failure is not rare: the lead-in half is entirely at the
    model's discretion, so any job whose model narrates before reporting is
    exposed on every run.

    Both texts below are the real openings and closings from those runs.
    """
    mod = _load_guard()
    for text in (
        "Now let me compile the full report:\n\n"
        "**Conclusion:** All systems stable. Key improvements: openbao_audit "
        "normalizing, sendmodalert halved, homepage crash loop down 63%. "
        "No new anomalies.\n\n"
        "— model: hermes-default",
        "Now let me update the memory with this run's findings and compare "
        "against the previous baseline.\n\n"
        "Clean: Splunk internal ERRs 0, auth failures 4, all indexes fresh.\n\n"
        "— model: hermes-default",
    ):
        assert mod._cron_output_validity_guard(JOB, "/var/log/x.json", text, True) == text


def test_a_rejection_quotes_the_text_it_judged() -> None:
    """Vikunja 1935: a verdict of "interrupted" must carry the evidence so it
    can be audited from the channel without opening the artifact."""
    mod = _load_guard()
    content = mod._cron_output_validity_guard(
        JOB, "/var/log/x.json", "Now let me check for new tickets since last run...", True)
    assert "trails off with an ellipsis" in content
    assert "tickets since last run..." in content
    content = mod._cron_output_validity_guard(
        JOB, "/var/log/x.json", "Let me look at the remaining hosts and then", True)
    assert "narration lead-in 'Let me look" in content
    assert "never reaches a terminal mark" in content
