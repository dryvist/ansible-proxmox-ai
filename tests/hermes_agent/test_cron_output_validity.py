"""Exercise the cron output-validity guard as rendered into the scheduler."""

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
    """Stand-in for Hermes' native silent-response matcher."""
    return text.strip().upper() in ("[SILENT]", "SILENT", "NO_REPLY", "NO REPLY")


def _load_guard(min_length=25):
    block = _task("Patch Hermes cron delivery with an output-validity guard")[
        "ansible.builtin.blockinfile"
    ]["block"]
    rendered = _ENV.from_string(block).render(hermes_agent_cron_min_output_length=min_length)
    mod = types.ModuleType("cron_output_validity")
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


def test_a_one_word_completion_is_rejected() -> None:
    mod = _load_guard()
    notice = mod._cron_output_validity_guard(JOB, "jobs/output/run-1/result.md", "Interesting", True)
    assert notice.startswith(
        f"{_MARKER} :warning: Cron 'anomaly-hunt' run 'run-1' failed "
    )
    assert "shorter than the minimum length" in notice
    assert "error class:" in notice
    assert "Next: review the run in Hermes." in notice
    assert "Raw run: jobs/output/run-1/result.md" in notice
    assert len(notice.splitlines()) == 1


def test_mid_reasoning_output_is_rejected_without_quoting_it() -> None:
    mod = _load_guard()
    notice = mod._cron_output_validity_guard(
        JOB, "jobs/output/run-2/result.md", "Now let me check for new tickets since last run...", True,
    )
    assert "output ended mid-thought" in notice
    assert "tickets since last run" not in notice


def test_finished_report_with_narration_leadin_is_delivered() -> None:
    mod = _load_guard()
    text = "Let me check the latest items. Here is the finished report with all results."
    assert mod._cron_output_validity_guard(JOB, "jobs/output/run-3/result.md", text, True) == text


def test_an_attribution_footer_does_not_hide_narration_or_truncation() -> None:
    mod = _load_guard()
    text = "Now let me check the remaining items...\n\n— model: hermes-default"
    notice = mod._cron_output_validity_guard(JOB, "jobs/output/run-4/result.md", text, True)
    assert "output ended mid-thought" in notice


def test_a_genuine_one_line_result_is_delivered_unchanged() -> None:
    mod = _load_guard()
    text = "No new tickets since last run."
    assert mod._cron_output_validity_guard(JOB, "jobs/output/run-5/result.md", text, True) == text


def test_model_attribution_footer_is_stripped_from_a_valid_report() -> None:
    mod = _load_guard()
    text = "Two tasks are due today: A and B.\n\n— model: hermes-default"
    delivered = mod._cron_output_validity_guard(JOB, "jobs/output/run-5a/result.md", text, True)
    assert delivered == "Two tasks are due today: A and B."
    assert "model:" not in delivered


def test_a_failed_run_is_never_rewritten() -> None:
    mod = _load_guard()
    text = "Timeout"
    assert mod._cron_output_validity_guard(JOB, "jobs/output/run-6/result.md", text, False) == text


def test_existing_failure_notices_are_not_double_flagged() -> None:
    mod = _load_guard()
    text = ":warning: Cron job 'anomaly-hunt' produced unparsed tool-call markup"
    assert mod._cron_output_validity_guard(JOB, "jobs/output/run-7/result.md", text, True) == text


def test_native_silent_responses_bypass_the_output_floor() -> None:
    mod = _load_guard()
    assert mod._cron_output_validity_guard(JOB, "jobs/output/run-8/result.md", "[SILENT]", True) == "[SILENT]"


def test_truncation_detector_edge_cases() -> None:
    looks_truncated = _load_guard()._cron_output_looks_truncated
    assert looks_truncated("Let me think about this")
    assert not looks_truncated("I'll be back.")
    assert looks_truncated("This analysis is still in progress...")
    assert looks_truncated("This analysis is still in progress…")
    assert not looks_truncated("Let's review the results. The report is complete.")
    assert not looks_truncated("Interesting")


def test_ok_json_envelope_delivers_stripped_outcome() -> None:
    mod = _load_guard()
    content = json.dumps({"status": "ok", "error": None, "outcome": "  Two tasks are due.  "})
    assert mod._cron_output_validity_guard(JOB, "jobs/output/run-9/result.md", content, True) == (
        "Two tasks are due."
    )


def test_ok_json_envelopes_without_outcome_are_silent() -> None:
    mod = _load_guard()
    for content in (
        json.dumps({"status": "ok", "error": None}),
        json.dumps({"status": "ok", "error": None, "outcome": "  "}),
    ):
        assert mod._cron_output_validity_guard(JOB, "jobs/output/run-9/result.md", content, True) == (
            "[SILENT]"
        )


def test_json_objects_arrays_and_scalars_fail_without_payload() -> None:
    mod = _load_guard()
    for content in (
        json.dumps({"message": "private detail"}),
        '["first", "second"]',
        '"a string"',
        "42",
        "null",
    ):
        notice = mod._cron_output_validity_guard(JOB, "jobs/output/run-9/result.md", content, True)
        assert "returned JSON instead of plain text" in notice
        assert "private detail" not in notice
        assert "{" not in notice
        assert "Raw run: jobs/output/run-9/result.md" in notice


def test_non_ok_json_envelope_fails_without_payload() -> None:
    mod = _load_guard()
    content = json.dumps({"status": "error", "error": "private detail"})
    notice = mod._cron_output_validity_guard(JOB, "jobs/output/run-9a/result.md", content, True)
    assert "JSON envelope status 'error'" in notice
    assert "private detail" not in notice
    assert "Raw run: jobs/output/run-9a/result.md" in notice


def test_json_in_a_code_fence_is_also_rejected() -> None:
    mod = _load_guard()
    content = '```json\n{"message":"private report"}\n```'
    notice = mod._cron_output_validity_guard(JOB, "jobs/output/run-10/result.md", content, True)
    assert "returned JSON instead of plain text" in notice
    assert "private report" not in notice
    assert "Raw run: jobs/output/run-10/result.md" in notice


def test_failure_notice_is_one_line_with_class_next_step_and_raw_path() -> None:
    mod = _load_guard()
    job = {"id": "vikunja-due-today", "name": "vikunja-due-today"}
    output_file = "/".join(("jobs", "output", "run-11", "2026-12-19_12-24-05.md"))
    notice = mod._cron_output_validity_guard(
        job, output_file, "Now let me check the latest tasks", True,
    )
    assert "vikunja-due-today" in notice
    assert "run-11" in notice
    assert "output ended mid-thought" in notice
    assert "error class:" in notice
    assert "Next: review the run in Hermes." in notice
    assert f"Raw run: {output_file}" in notice
    assert len(notice.splitlines()) == 1
