"""untrusted_classify refuses an untrusted key unless a local classifier labels its text public.

Loaded from source with litellm, fastapi and httpx stubbed for each test, like the other
callback tests. The classify POST is replaced, so no network call is made.
"""

from __future__ import annotations

import ast
import asyncio
import sys
import types
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SOURCE = REPO_ROOT / "roles/llm_router/files/callbacks/untrusted_classify.py"
MASTER = "sk-master-under-test"
MODEL = "classify-under-test"
URL = "http://classify.example.test/v1/chat/completions"
MAX_CHARS_ENV = "LLM_ROUTER_UNTRUSTED_CLASSIFY_MAX_CHARS"
OVERLAP_CHARS_ENV = "LLM_ROUTER_UNTRUSTED_CLASSIFY_OVERLAP_CHARS"
MAX_CHUNKS_ENV = "LLM_ROUTER_UNTRUSTED_CLASSIFY_MAX_CHUNKS"


@pytest.fixture
def ns(monkeypatch):
    custom_logger = types.ModuleType("litellm.integrations.custom_logger")
    custom_logger.CustomLogger = type("CustomLogger", (), {})
    litellm = types.ModuleType("litellm")
    litellm.__path__ = []
    integrations = types.ModuleType("litellm.integrations")
    integrations.__path__ = []
    fastapi = types.ModuleType("fastapi")

    class HTTPException(Exception):
        def __init__(self, status_code, detail):
            self.status_code, self.detail = status_code, detail

    fastapi.HTTPException = HTTPException
    # Only imported by the module; every test replaces _post, so no client is built.
    httpx = types.ModuleType("httpx")
    httpx.TimeoutException = type("TimeoutException", (Exception,), {})
    httpx.HTTPStatusError = type("HTTPStatusError", (Exception,), {})
    monkeypatch.setitem(sys.modules, "litellm", litellm)
    monkeypatch.setitem(sys.modules, "litellm.integrations", integrations)
    monkeypatch.setitem(sys.modules, "litellm.integrations.custom_logger", custom_logger)
    monkeypatch.setitem(sys.modules, "fastapi", fastapi)
    monkeypatch.setitem(sys.modules, "httpx", httpx)
    monkeypatch.setenv("LLM_ROUTER_UNTRUSTED_CLASSIFY_MODEL", MODEL)
    monkeypatch.setenv("LLM_ROUTER_UNTRUSTED_CLASSIFY_URL", URL)
    monkeypatch.setenv("LLM_ROUTER_MASTER_KEY", MASTER)
    monkeypatch.setenv(MAX_CHARS_ENV, "16000")
    monkeypatch.setenv(OVERLAP_CHARS_ENV, "512")
    monkeypatch.setenv(MAX_CHUNKS_ENV, "8")
    monkeypatch.setenv("LLM_ROUTER_UNTRUSTED_CLASSIFY_TIMEOUT_SECONDS", "30")
    out: dict = {}
    exec(compile(SOURCE.read_text(), str(SOURCE), "exec"), out)  # noqa: S102 - our own file
    return out


class Classifier:
    """Stands in for the classify POST and records every call."""

    def __init__(self, reply=None, exc=None, delay=0.0):
        self.reply, self.exc, self.delay = reply, exc, delay
        self.calls = []

    async def __call__(self, url, key, body, timeout):
        self.calls.append({"url": url, "key": key, "body": body, "timeout": timeout})
        if self.delay:
            await asyncio.sleep(self.delay)
        if self.exc is not None:
            raise self.exc
        return {"choices": [{"message": {"content": self.reply}}]}


class Scripted(Classifier):
    """Each call takes the next outcome: a label, or an exception to raise."""

    def __init__(self, *outcomes):
        super().__init__()
        self.outcomes = list(outcomes)

    async def __call__(self, url, key, body, timeout):
        self.calls.append({"url": url, "key": key, "body": body, "timeout": timeout})
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return {"choices": [{"message": {"content": outcome}}]}


def _key(tier):
    metadata = {} if tier is None else {"trust_tier": tier}
    return types.SimpleNamespace(key_alias="caller-under-test", metadata=metadata)


def _data(text="hello there"):
    return {"model": "caller-under-test", "messages": [{"role": "user", "content": text}]}


def _run(ns, key, data):
    return asyncio.run(ns["proxy_handler_instance"].async_pre_call_hook(key, None, data, "acompletion"))


def _refused(ns, key, data):
    with pytest.raises(ns["HTTPException"]) as exc:
        _run(ns, key, data)
    assert exc.value.status_code == 403
    return exc.value


def test_source_parses():
    ast.parse(SOURCE.read_text())


@pytest.mark.parametrize("tier", ["trusted", None])
def test_keys_not_marked_untrusted_are_never_classified(ns, monkeypatch, tier):
    classifier = Classifier(reply="sensitive")
    monkeypatch.setitem(ns, "_post", classifier)
    data = _data("the private plan")
    assert _run(ns, _key(tier), data) is data
    assert classifier.calls == []


def test_untrusted_key_with_public_label_passes(ns, monkeypatch):
    classifier = Classifier(reply="public")
    monkeypatch.setitem(ns, "_post", classifier)
    data = _data()
    assert _run(ns, _key("untrusted"), data) is data
    assert len(classifier.calls) == 1


def test_untrusted_key_with_sensitive_label_is_refused(ns, monkeypatch):
    monkeypatch.setitem(ns, "_post", Classifier(reply="sensitive"))
    _refused(ns, _key("untrusted"), _data())


def test_classifier_error_is_refused(ns, monkeypatch):
    monkeypatch.setitem(ns, "_post", Classifier(exc=RuntimeError("backend down")))
    _refused(ns, _key("untrusted"), _data())


def test_classifier_timeout_is_refused(ns, monkeypatch):
    monkeypatch.setenv("LLM_ROUTER_UNTRUSTED_CLASSIFY_TIMEOUT_SECONDS", "0.01")
    monkeypatch.setitem(ns, "_post", Classifier(reply="public", delay=1.0))
    _refused(ns, _key("untrusted"), _data())


def test_classifier_timeout_then_public_passes(ns, monkeypatch):
    classifier = Scripted(ns["httpx"].TimeoutException("slow"), "public")
    monkeypatch.setitem(ns, "_post", classifier)
    data = _data()
    assert _run(ns, _key("untrusted"), data) is data
    assert len(classifier.calls) == 2


def test_classifier_timeout_twice_is_refused(ns, monkeypatch, caplog):
    classifier = Scripted(asyncio.TimeoutError(), ns["httpx"].TimeoutException("slow"))
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _key("untrusted"), _data())
    assert len(classifier.calls) == 2
    assert "classifier timeout" in caplog.text


def test_classifier_timeout_then_error_is_refused(ns, monkeypatch, caplog):
    classifier = Scripted(ns["httpx"].TimeoutException("slow"), RuntimeError("backend down"))
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _key("untrusted"), _data())
    assert len(classifier.calls) == 2
    assert "classifier error" in caplog.text


def test_classifier_error_is_not_retried(ns, monkeypatch):
    classifier = Scripted(RuntimeError("backend down"), "public")
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _key("untrusted"), _data())
    assert len(classifier.calls) == 1


class BudgetClock:
    """A monotonic clock that advances only when the classify path sleeps."""

    def __init__(self):
        self.now = 0.0
        self.waits = []

    def monotonic(self):
        return self.now

    async def sleep(self, seconds):
        self.waits.append(seconds)
        self.now += seconds


def _saturated_budget(ns, monkeypatch):
    """Freeze the chunk's budget clock so 429 retries run in an instant."""
    clock = BudgetClock()
    fake_time = types.ModuleType("time")
    fake_time.monotonic = clock.monotonic
    monkeypatch.setitem(ns, "time", fake_time)
    monkeypatch.setattr(asyncio, "sleep", clock.sleep)
    return clock


def test_saturated_lane_retries_until_the_chunk_is_classified(ns, monkeypatch):
    clock = _saturated_budget(ns, monkeypatch)
    classifier = Scripted(ns["_Saturated"](retry_after="2"), "public")
    monkeypatch.setitem(ns, "_post", classifier)
    data = _data()
    assert _run(ns, _key("untrusted"), data) is data
    assert len(classifier.calls) == 2
    assert clock.waits == [2.0]


def test_saturated_lane_retry_after_is_capped_at_four_seconds(ns, monkeypatch):
    clock = _saturated_budget(ns, monkeypatch)
    classifier = Scripted(ns["_Saturated"](retry_after="99"), "public")
    monkeypatch.setitem(ns, "_post", classifier)
    data = _data()
    assert _run(ns, _key("untrusted"), data) is data
    assert clock.waits == [4.0]


def test_saturated_lane_on_every_attempt_refuses_within_budget(ns, monkeypatch, caplog):
    clock = _saturated_budget(ns, monkeypatch)
    classifier = Scripted(*[ns["_Saturated"]() for _ in range(32)])
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _key("untrusted"), _data())
    # The chunk spends its whole timeout budget waiting, and the waits stay
    # exponential from 0.5 s under the 4 s cap.
    assert len(classifier.calls) >= 2
    assert all(0.0 < wait <= 4.0 for wait in clock.waits)
    assert clock.waits[0] <= 0.5
    assert clock.now < 30.0
    assert "classifier error" in caplog.text


def test_saturated_retry_does_not_add_a_second_timeout_retry(ns, monkeypatch, caplog):
    _saturated_budget(ns, monkeypatch)
    classifier = Scripted(
        ns["_Saturated"](),
        ns["httpx"].TimeoutException("slow"),
        ns["httpx"].TimeoutException("slow"),
    )
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _key("untrusted"), _data())
    assert len(classifier.calls) == 3
    assert "classifier timeout" in caplog.text


def test_other_http_errors_refuse_with_exactly_one_attempt(ns, monkeypatch):
    classifier = Scripted(ns["httpx"].HTTPStatusError("500 Internal Server Error"), "public")
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _key("untrusted"), _data())
    assert len(classifier.calls) == 1


def test_classifier_httpx_timeout_is_logged_as_timeout(ns, monkeypatch, caplog):
    monkeypatch.setitem(ns, "_post", Classifier(exc=ns["httpx"].TimeoutException("read timed out")))
    _refused(ns, _key("untrusted"), _data())
    assert "classifier timeout" in caplog.text
    assert "classifier error" not in caplog.text


@pytest.mark.parametrize("reply", ["", "public.", "I think it is public", "PUBLIC please", None, 7])
def test_unparsable_label_is_refused(ns, monkeypatch, reply):
    monkeypatch.setitem(ns, "_post", Classifier(reply=reply))
    _refused(ns, _key("untrusted"), _data())


@pytest.mark.parametrize("reply", [" Public\n", "PUBLIC"])
def test_public_label_ignores_case_and_surrounding_space(ns, monkeypatch, reply):
    monkeypatch.setitem(ns, "_post", Classifier(reply=reply))
    data = _data()
    assert _run(ns, _key("untrusted"), data) is data


def test_missing_settings_refuse_without_a_call(ns, monkeypatch):
    monkeypatch.delenv("LLM_ROUTER_UNTRUSTED_CLASSIFY_MODEL")
    classifier = Classifier(reply="public")
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _key("untrusted"), _data())
    assert classifier.calls == []


def test_request_without_text_is_refused_without_a_call(ns, monkeypatch):
    classifier = Classifier(reply="public")
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _key("untrusted"), {"model": "caller-under-test", "messages": []})
    assert classifier.calls == []


def test_responses_input_text_is_classified(ns, monkeypatch):
    classifier = Classifier(reply="public")
    monkeypatch.setitem(ns, "_post", classifier)
    data = {
        "model": "caller-under-test",
        "input": [{"role": "user", "content": [{"type": "input_text", "text": "from the input field"}]}],
    }
    _run(ns, _key("untrusted"), data)
    assert "from the input field" in classifier.calls[0]["body"]["messages"][1]["content"]


def test_classifier_pass_through_state_is_classified(ns, monkeypatch):
    classifier = Classifier(reply="sensitive")
    monkeypatch.setitem(ns, "_post", classifier)
    data = {"state": "from the state field", "questions": {"route": {"type": "choice"}}}
    _refused(ns, _key("untrusted"), data)
    assert "from the state field" in classifier.calls[0]["body"]["messages"][1]["content"]


def _route_key(route_local, tier="untrusted"):
    metadata = {"trust_tier": tier, "route_local": route_local}
    return types.SimpleNamespace(key_alias="caller-under-test", metadata=metadata)


def test_untrusted_key_on_a_local_route_is_cleared_without_a_classify_call(ns, monkeypatch):
    classifier = Classifier(reply="sensitive")
    monkeypatch.setitem(ns, "_post", classifier)
    data = _data("the private repository source")
    assert _run(ns, _route_key(True), data) is data
    assert classifier.calls == []


@pytest.mark.parametrize("route_local", [False, None, "true", 1])
def test_untrusted_key_without_a_strict_local_route_is_still_refused(ns, monkeypatch, route_local):
    classifier = Classifier(reply="sensitive")
    monkeypatch.setitem(ns, "_post", classifier)
    _refused(ns, _route_key(route_local), _data("the private repository source"))
    assert len(classifier.calls) == 1


def test_route_local_marker_on_a_trusted_key_changes_nothing(ns, monkeypatch):
    classifier = Classifier(reply="sensitive")
    monkeypatch.setitem(ns, "_post", classifier)
    data = _data()
    assert _run(ns, _route_key(True, tier="trusted"), data) is data
    assert classifier.calls == []


def test_classify_call_is_local_capped_and_uses_the_master_key(ns, monkeypatch):
    monkeypatch.setenv(MAX_CHARS_ENV, "5")
    monkeypatch.setenv(OVERLAP_CHARS_ENV, "2")
    classifier = Classifier(reply="public")
    monkeypatch.setitem(ns, "_post", classifier)
    _run(ns, _key("untrusted"), _data("abcde"))
    call = classifier.calls[0]
    assert call["url"] == URL
    assert call["key"] == MASTER
    assert call["timeout"] == 30.0
    body = call["body"]
    assert body["model"] == MODEL
    assert body["temperature"] == 0
    assert body["max_tokens"] == 4
    assert body["chat_template_kwargs"] == {"enable_thinking": False}
    user = body["messages"][1]["content"]
    assert "abcde" in user
    assert user == "<text>\nabcde\n</text>"


@pytest.mark.parametrize("tool", [False, True])
def test_sensitive_suffix_and_tool_content_are_classified_in_full(ns, monkeypatch, tool):
    data = _data("public prefix")
    if tool:
        data["messages"].extend([
            {"role": "assistant", "content": None, "tool_calls": [
                {"id": "call-test", "type": "function", "function": {
                    "name": "lookup", "arguments": '{"query": "sensitive argument"}',
                }},
            ]},
            {"role": "tool", "tool_call_id": "call-test", "content": "sensitive result"},
        ])
    else:
        data["messages"].append({"role": "user", "content": "sensitive suffix"})
    calls = []

    async def classify(url, key, body, timeout):
        text = body["messages"][1]["content"]
        calls.append(text)
        label = "sensitive" if "sensitive" in text else "public"
        return {"choices": [{"message": {"content": label}}]}

    monkeypatch.setitem(ns, "_post", classify)
    _refused(ns, _key("untrusted"), data)
    assert len(calls) == 1
    assert "public prefix" in calls[0]
    assert ("sensitive argument" if tool else "sensitive suffix") in calls[0]
    if tool:
        assert "sensitive result" in calls[0]


@pytest.mark.parametrize("kind", ["image_url", "input_audio", "file", "unknown"])
def test_unsupported_content_is_refused_without_a_call(ns, monkeypatch, kind):
    classifier = Classifier(reply="public")
    monkeypatch.setitem(ns, "_post", classifier)
    data = _data()
    data["messages"].append({"role": "user", "content": [{"type": kind, "data": "opaque"}]})
    _refused(ns, _key("untrusted"), data)
    assert classifier.calls == []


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
