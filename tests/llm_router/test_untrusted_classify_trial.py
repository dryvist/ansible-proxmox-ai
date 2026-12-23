"""The decision model's trial answers beside the check, logs no text and never changes a request."""

from __future__ import annotations

import asyncio
import re

import pytest

from test_untrusted_classify import Classifier, _data, _key, ns


class DecisionTrial(Classifier):
    """Answers chat calls with a label and decision calls with a choice."""

    async def __call__(self, url, key, body, timeout):
        reply = await super().__call__(url, key, body, timeout)
        if "questions" in body:
            return {"answers": {"q": {"choice": "sensitive", "probabilities": {"sensitive": 0.98}}}}
        return reply


def _run_with_trial(ns, key, data):
    async def run():
        try:
            return await ns["proxy_handler_instance"].async_pre_call_hook(key, None, data, "acompletion")
        finally:
            await asyncio.gather(*ns["_trials"])

    return asyncio.run(run())


@pytest.fixture
def trial_ns(ns, monkeypatch):
    monkeypatch.setenv("LLM_ROUTER_DECISION_TRIAL_MODEL", "decision-under-test")
    monkeypatch.setenv("LLM_ROUTER_DECISION_TRIAL_URL", "http://decision.example.test/v1/systemone")
    return ns


@pytest.mark.parametrize(("tier", "calls"), [("public", 1), ("untrusted", 2), ("trusted", 0)])
def test_decision_trial_logs_its_answer_and_changes_nothing(trial_ns, monkeypatch, caplog, tier, calls):
    classifier = DecisionTrial(reply="public")
    monkeypatch.setitem(trial_ns, "_post", classifier)
    data = _data("the private plan")
    with caplog.at_level("INFO", logger="LiteLLM Proxy"):
        assert _run_with_trial(trial_ns, _key(tier), data) is data
    assert len(classifier.calls) == calls
    assert ("choice=sensitive" in caplog.text) is (calls > 0)
    assert "the private plan" not in caplog.text


def test_failing_decision_trial_lets_the_request_pass(trial_ns, monkeypatch, caplog):
    monkeypatch.setitem(trial_ns, "_post", Classifier(exc=RuntimeError("the private plan")))
    data = _data("the private plan")
    with caplog.at_level("INFO", logger="LiteLLM Proxy"):
        assert _run_with_trial(trial_ns, _key("public"), data) is data
    assert "choice=RuntimeError" in caplog.text
    assert "the private plan" not in caplog.text


def test_decision_trial_sends_only_the_newest_part_of_the_conversation(trial_ns, monkeypatch):
    classifier = DecisionTrial(reply="public")
    monkeypatch.setitem(trial_ns, "_post", classifier)
    limit = trial_ns["_TRIAL_MAX_CHARS"]
    tools = [{"type": "function", "function": {"name": "read", "description": "Read a file"}}]
    data = {**_data("old" + "n" * limit), "system": "You are an agent.", "tools": tools}
    _run_with_trial(trial_ns, _key("public"), data)
    assert classifier.calls[0]["body"]["state"] == "n" * limit


def test_decision_trial_marks_the_turns_of_one_conversation(trial_ns, monkeypatch, caplog):
    monkeypatch.setitem(trial_ns, "_post", DecisionTrial(reply="public"))
    first, answer = {"role": "user", "content": "Fix the test"}, {"role": "assistant", "content": "Done"}
    other = {"role": "user", "content": "Write the page"}
    with caplog.at_level("INFO", logger="LiteLLM Proxy"):
        for messages in ([first], [first, answer, other], [other]):
            _run_with_trial(trial_ns, _key("public"), {"messages": messages})
    marks = re.findall(r"conversation=(\w{8})", caplog.text)
    assert marks[0] == marks[1] != marks[2]
