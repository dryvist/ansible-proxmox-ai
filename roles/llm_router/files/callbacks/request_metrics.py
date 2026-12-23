"""Emit one structured JSON line per request so per-model-group review latency
is measurable from the log platform.

Registered from litellm_settings.callbacks: "request_metrics.proxy_handler_instance"
(config.yaml.j2). LiteLLM's own success/failure logging hooks (below) are the
callback-writer's documented per-request extension point; the JSON line goes
to stdout, which the systemd unit already ships to the journal, forwarded by
the existing llm_router rsyslog route to index=llm, sourcetype=litellm:proxy
(defaults/main/70-syslog.yml) — no new pipeline needed.

Reads litellm's own StandardLoggingPayload (kwargs["standard_logging_object"])
rather than the raw provider response, since that payload is already
normalized across every backend this proxy fronts. NEVER logs prompt/response
content — only the fields named below, all metadata about the call.

`model_group` is the SERVING group, not the one originally asked for: on a
fallback the router overwrites it with the fallback target before the retry
(see docs/LLM_ROUTER_OBSERVABILITY.md, "Identifying a fallback" — verified
there against the pinned litellm distribution). No field survives in kwargs
carrying the pre-fallback group, so it is not fabricated here.

`trace_id` is NOT a per-request depth counter — the earlier draft of this
file used `previous_models` for that, but that list lives on the shared
Router instance (`router.py:714`), not scoped to one request, so it double-
counts under concurrent load. `trace_id` is the one litellm.utils.types.StandardLoggingPayload
field actually scoped per originating call: every rung a fallback chain
attempts logs its own success/failure event sharing the same `trace_id`, so
chain depth for one request is `stats count by trace_id` in Splunk, not a
field this callback needs to compute.
"""

import json
from urllib.parse import urlparse
from uuid import uuid4

from fastapi import HTTPException
from litellm.integrations.custom_logger import CustomLogger


def _host_only(api_base):
    """api_base may carry a full URL; keep the host, never the path/query."""
    if not api_base:
        return None
    return urlparse(api_base).hostname or api_base


def _cached_prompt_tokens(usage):
    """Cached prompt tokens from the usage block: 0 when it has prompt-token details without a cached count, None
    when it has no prompt-token details at all."""
    details = usage.get("prompt_tokens_details") if isinstance(usage, dict) else None
    if not isinstance(details, dict):
        return None
    return int(details.get("cached_tokens") or 0)


def build_record(kwargs, response_obj, start_time, end_time):
    """Pure function so it's testable without a real litellm proxy or hooks."""
    payload = kwargs.get("standard_logging_object") or {}
    metadata = payload.get("metadata") or {}
    error_info = payload.get("error_information") or {}
    contract = metadata.get("requester_metadata") or {}

    start = payload.get("startTime")
    end = payload.get("endTime")
    latency_ms = (end - start) * 1000 if isinstance(start, (int, float)) and isinstance(end, (int, float)) else None
    completion_start = payload.get("completionStartTime")
    ttft_ms = (
        (completion_start - start) * 1000
        if isinstance(completion_start, (int, float)) and isinstance(start, (int, float)) and completion_start > start
        else None
    )

    record = {
        "ts": end if isinstance(end, (int, float)) else start,
        "event": "llm_request",
        "model_group": payload.get("model_group"),
        "model": contract.get("model") or payload.get("model"),
        "api_base": _host_only(payload.get("api_base")),
        "status": payload.get("status"),
        "error_class": error_info.get("error_class"),
        "latency_ms": latency_ms,
        "ttft_ms": ttft_ms,
        "prompt_tokens": payload.get("prompt_tokens"),
        "cached_prompt_tokens": _cached_prompt_tokens(metadata.get("usage_object")),
        "completion_tokens": payload.get("completion_tokens"),
        "cache_hit": payload.get("cache_hit"),
        "key_alias": contract.get("key_alias"),
        "call_id": payload.get("litellm_call_id") or payload.get("id"),
        "trace_id": payload.get("trace_id"),
    }
    # Emit only the explicit contract, never arbitrary metadata or credentials.
    safe_fields = (
        "agent", "privacy_class", "accelerator",
        "client", "runtime", "runner", "purpose", "tier", "environment", "release",
        "session_id", "trace_user_id", "trace_name", "generation_name", "tool_category", "tool_name",
        "engine", "profile", "quant", "kv_dtype", "ctx_per_slot", "slots", "concurrency",
        "power_limit", "thinking", "suite", "dataset", "run_id",
    )
    record.update({field: contract[field] for field in safe_fields if field in contract})
    return record


def apply_deployment_contract(kwargs):
    """Use the router-stamped deployment for every attempt, including fallbacks."""
    params = kwargs.get("litellm_params") or {}
    metadata = params.get("litellm_metadata") or params.get("metadata") or {}
    payload = kwargs.get("standard_logging_object") or {}
    model_info = metadata.get("model_info") or {}
    selected = {
        "model": metadata.get("deployment"),
        "accelerator": model_info.get("accelerator"),
    }
    for target in (metadata, payload.setdefault("metadata", {})):
        for carrier in ("requester_metadata", "spend_logs_metadata", "trace_metadata"):
            contract = target.setdefault(carrier, {})
            contract.update(selected)
        target.update(selected)
    return kwargs


def apply_trace_contract(data, key_metadata, key_alias=None):
    """Fill key defaults, preserve request attribution, and validate benchmarks."""
    slot = "litellm_metadata" if "litellm_metadata" in data else "metadata"
    metadata = data.setdefault(slot, {})
    authenticated_alias = key_alias if isinstance(key_alias, str) else None
    defaults = (key_metadata or {}).get("trace_defaults") or {}
    if not defaults:
        defaults = {"client": key_alias or "unattributed", "runner": "unattributed", "purpose": "unattributed"}
    request_attribution = {field: metadata.get(field) for field in ("runner", "purpose", "tier")}
    metadata.update(defaults)
    metadata.update({field: value for field, value in request_attribution.items() if value not in (None, "")})
    metadata["agent"] = defaults.get("agent") or metadata.get("agent") or key_alias or defaults["client"]
    metadata["privacy_class"] = "public" if (key_metadata or {}).get("privacy_class") == "public" else "private"
    # Deployment identity is assigned only after the router selects an attempt.
    deployment_fields = dict.fromkeys(("model", "accelerator"))
    metadata.update(deployment_fields)
    session = data.get("litellm_session_id") or metadata.get("session_id")
    metadata["session_id"] = session or metadata.get("run_id") or data.get("litellm_trace_id") or metadata.get("trace_id") or uuid4().hex
    for field, fallback in {
        "trace_user_id": data.get("user") or defaults["client"],
        "trace_name": metadata["runner"] + "/" + metadata["purpose"],
        "trace_release": defaults.get("release"),
        "trace_version": defaults.get("release"),
    }.items():
        if metadata.get(field) is None or metadata.get(field) == "":
            metadata[field] = fallback
    if not metadata.get("generation_name"):
        metadata["generation_name"] = metadata["trace_name"]
    if not data.get("user"):
        data["user"] = metadata["trace_user_id"]
    required = (key_metadata or {}).get("trace_required") or []
    fields = list(defaults) + ["agent", "tier", "privacy_class", "model", "accelerator",
                               "session_id", "trace_user_id", "trace_name", "generation_name", "trace_release", "trace_version",
                               "tool_category", "tool_name"] + required
    contract = {field: metadata[field] for field in fields if metadata.get(field) is not None}
    # Attribution comes from the authenticated key, even when callers supplied metadata.
    contract["key_alias"] = authenticated_alias
    contract.update(deployment_fields)
    # Failure exporters also see trusted attribution when validation rejects a call.
    for carrier in ("requester_metadata", "spend_logs_metadata", "trace_metadata"):
        existing = metadata.get(carrier)
        metadata[carrier] = {**(existing if isinstance(existing, dict) else {}), **contract}
    if defaults.get("purpose") == "benchmark":
        if not required:
            raise HTTPException(status_code=400, detail="Missing benchmark trace requirements")
        missing = [field for field in required
                   if not isinstance(metadata.get(field), (str, int, float, bool)) or metadata[field] == ""]
        if missing:
            raise HTTPException(status_code=400, detail="Missing benchmark metadata: " + ", ".join(missing))
    return data


class RequestMetrics(CustomLogger):
    # Validate individual records on gateway batch-content scanning paths too.
    enforces_request_content = True

    async def async_pre_call_hook(self, user_api_key_dict, cache, data: dict, call_type: str):
        stamped = "user" not in data
        data = apply_trace_contract(data, user_api_key_dict.metadata, getattr(user_api_key_dict, "key_alias", None))
        if stamped and call_type == "pass_through_endpoint":
            # LiteLLM forwards this body unchanged, and a strict backend rejects a field its caller never sent.
            data.pop("user", None)
        return data

    async def async_logging_hook(self, kwargs, result, call_type):
        # LiteLLM runs logging hooks before success exporters and token counters.
        return apply_deployment_contract(kwargs), result

    async def async_log_success_event(self, kwargs, response_obj, start_time, end_time):
        apply_deployment_contract(kwargs)
        print(json.dumps(build_record(kwargs, response_obj, start_time, end_time)), flush=True)

    async def async_log_failure_event(self, kwargs, response_obj, start_time, end_time):
        # Failure exporters run in callback order, with this callback first.
        apply_deployment_contract(kwargs)
        print(json.dumps(build_record(kwargs, response_obj, start_time, end_time)), flush=True)


proxy_handler_instance = RequestMetrics()
