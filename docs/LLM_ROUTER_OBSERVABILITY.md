# Router observability

What the router records and which record may be measured against. Written down
once so it is not re-derived differently each time someone asks, and split out
of `roles/llm_router/README.md` for the reason that file's per-file token
budget exists: a reader changing a role setting should not have to read a
measurement definition to find it.

## Health endpoints

`/health/liveliness` is unauthenticated by design — it is LiteLLM's
load-balancer probe — so Traefik health checks need no credential.

## One trace path

**The request log is the measurement of record.** With a database attached, the
proxy writes one `LiteLLM_SpendLogs` row per request carrying `model` and
`model_group` (the deployment selected; fallback replaces the requested group),
`model_id` and `api_base` (the deployment actually selected), `status`, token
counts, `request_duration_ms`, and `metadata.user_api_key_alias`. The row does
not preserve the originally requested group. Until the `request_metrics`
callback below, nothing else in this fabric recorded which deployment served a
request without a database attached. The settings that arm it, and the
reasoning for each, are in `roles/llm_router/defaults/main/45-database.yml`.

The router uses LiteLLM's `otel` callback with `OTEL_EXPORTER=otlp_http` and the
configured `ai_orchestration_otel_endpoint`. The collector routes traces to its
configured destinations. `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=span_only`
and `callback_settings.otel.message_logging: true` attach prompts and
completions to the spans. A request with the header
`x-litellm-enable-message-redaction: true` keeps its text out of them, and every
caller of the `recorder` and `recorder-medium` roles must send it: the OTel path
does not read the `turn_off_message_logging` those roles set. The untrusted-text
classifier sends it. Each question is stored under several attribute names, so a
span holds the text several times. `langfuse.observation.input` is the complete
one: it holds the system prompt for every call type. The Prometheus callback
remains a separate path for routing counters.

LiteLLM Prometheus counters carry registry-derived tier and billing-class
labels alongside model and provider. The existing remote-write pipeline sends
those counters to the configured Prometheus and Splunk destinations. The
rendered settings establish the intended routes; live trace and counter
delivery remain external observations. **Do not use traces as a token
measurement source; use the counters and verify their delivery live.**

## Per-attempt event in the log platform (`event=llm_request`)

The `LiteLLM_SpendLogs` row above needs a database attached
(`45-database.yml`). The `request_metrics` callback
(`files/callbacks/request_metrics.py`) closes that gap independent of the
store: it fires on each success and failure callback event and writes one JSON
line per attempt to stdout. A fallback chain can therefore produce multiple
lines for one originating request. The existing journal → llm_router rsyslog
route carries them to `index=llm`, `sourcetype=litellm:proxy`
(`defaults/main/70-syslog.yml`) — no new pipeline.

Fields: `ts`, `event` (`llm_request`), `model_group` (the SERVING group —
see "Identifying a fallback" below for why, not the one originally asked
for), `model`, `api_base` (host only), `status`, `error_class`,
`latency_ms`, `ttft_ms`, `prompt_tokens`, `completion_tokens`, `cache_hit`,
`key_alias`, `call_id` (this attempt), `trace_id` (shared by every rung one
originating request's fallback chain attempts — `stats count by trace_id`
turns that into a per-request chain depth, the exact per-request question
"Identifying a fallback" below says the spend-log row cannot answer). Never
carries prompt or response content.

```spl
index=llm sourcetype="litellm:proxy" event=llm_request
| spath
| stats p50(latency_ms) p95(latency_ms) count by model_group, model
```

Not verified against a live index: this repo owns no Splunk props/transforms
for `sourcetype=litellm:proxy` (Splunk-side config lives in the app repo), so
whether `spath` parses the line directly or needs a `rex` to strip a syslog
header first is unconfirmed here. If `spath` finds no fields, extract the
trailing JSON object explicitly: `| rex "(?<_json>\{.*\})$" | spath
input=_json`.

## Identifying a fallback: what does not work, and why

"Did a fallback chain run for this request" is a question this fabric has spent
real effort on, so the answer is recorded here rather than re-derived.

**The spend-log row cannot answer it, and the obvious reading of the columns is
a trap.** It is tempting to treat `model` as the name asked for and
`model_group` as the deployment selected, and call a difference a fallback. That
is wrong in both directions, verified against the pinned distribution:

- `model` is the **selected** deployment's upstream model string, reconstructed
  with its provider prefix. It is not the caller's requested name.
- `model_group` is the public name of the **selected** deployment too. On a
  fallback the router overwrites the request's `model_group` with the fallback
  target before the retry, so the row records where the request landed and not
  where it started.
- The two therefore differ on essentially every row by construction, fallback or
  not. A query built on that comparison reports a fallback rate near 100%.
- The router does track the chain as `previous_models`, but the spend-log
  metadata is built from a fixed allowlist that does not include it, so it never
  reaches the database.
- `routing_decision` in that allowlist is auto-router provenance (complexity,
  adaptive and quality strategies) and says nothing about fallbacks.
- `attempted_retries` counts retries **within** one group and is reset when a
  fallback enters the next one, so it is not a chain depth.

**What answers it, and is now configured.** Two instruments, deliberately
complementary rather than redundant.

*Fallback counters.* The router emits dedicated success and failure fallback
events carrying the model group originally asked for alongside the one that
served. In the pinned distribution exactly one shipped consumer implements them,
the Prometheus integration, which turns each into a labelled counter recording
the requested model, the serving model, the caller's key alias and the status
code that triggered the fallback. It is enabled as a callback
(`defaults/main/60-ops.yml`), and its Python package is installed explicitly
because LiteLLM declares it under a different extra than the one this role
installs — without that line the callback raises on startup. The metrics
endpoint authenticates by default and is left that way, since these counters
carry model names and key aliases. Cost is one counter increment per fallback,
so it is volume-independent and survives any later logging change. It answers
"did chains run, from which group to which, how often, triggered by what" at
aggregate granularity, not per request.

*The router's own log.* Per-request detail needs the router's informational
records, and those were unreachable. At import LiteLLM attaches a handler to its
three named loggers and sets **no level** on them (`_logging.py:353-360`), so
they inherit the root's WARNING: warnings and errors pass, informational records
are dropped **at the logger**. The supported fix is `LITELLM_LOG=INFO` in the
EnvironmentFile, and it works because it is read twice: at import it sets the
attached handler's threshold (`_logging.py:137-143`; default DEBUG, so it never
blocked INFO, and it carries the secret-redaction filter), and at proxy init the
not-debug branch of `initialize()` calls `setLevel(INFO)` on exactly those three
loggers (`proxy_server.py:7416-7433`), not on every library. The debug switches
are refused: they raise *every* logger to debug, which on a proxy carrying
prompts is a data-exposure change rather than a diagnostic.

**Not a `--log_config` dictConfig.** A non-incremental `dictConfig` removes
every existing handler from any logger it names (`logging/config.py`,
`common_logger_config`), whether or not it supplies handlers. Naming the
router logger there strips the handler LiteLLM attached at import together with
its redaction filter, so records fall to the last-resort handler, which admits
WARNING and above only and redacts nothing. A `dictConfig` for this proxy must
own the handler and re-install both filters explicitly, or not name these
loggers at all. The retention test asserts the unit carries no such flag.

### What the pair makes decidable, which is the point of both

A request that ends in a refusal looks identical in the router's ordinary
informational log whether it was refused on the first attempt or after a chain
ran and exhausted every rung. The line in that log that would tell them apart
is emitted at more than one chain depth and carries no depth marker, and the
records that would have disambiguated it sit below the level the loggers were
running at — so nothing in that log could separate the two, in either
direction.

That distinction is not academic: it decides whether the remedy is more capacity
at the first rung, or whether adding capacity there merely moves the same
failure further down the chain. Choosing wrong means doing work that changes
nothing and reporting it as a fix.

Neither instrument settles it alone, and that is why both are configured:

- The **counters** answer it in the form the question actually takes — a ratio
  of how often a chain starts against how often a request ends terminally. No
  join, and no per-request record, is needed to compute that.
- The **scoped router log** makes an individual decision readable when someone
  needs to look at one rather than count them.

A per-request record in the **database** joining to the spend log would be
strictly more information that does not change this decision, at the cost of
running custom logging code on the guest. It is deliberately not built. The
`request_metrics` event above is not that: it writes to the log platform, not
the database, for a different question (per-model-group latency, not chain-
depth disambiguation) — `trace_id` incidentally makes chain depth answerable
too, but that is not why the callback exists. It writes one event per attempt;
grouping events by `trace_id` distinguishes a first-attempt failure from a
chain that exhausts multiple rungs. The database spend-log row records the
selected model group and does not preserve the originally requested group.

## Known limits of the measurement

- **Caller attribution is partial.**
  `metadata.user_api_key_alias` is populated only for callers holding a virtual
  key (`roles/llm_router/defaults/main/56-virtual-keys.yml`). Everything still
  on the master key shares one hashed `api_key` value, so those requests are
  counted but not separated. Splitting metrics *by caller* needs that closed
  first.
- **The window is bounded by retention.** Rows older than the retention period
  in `45-database.yml` are deleted by the proxy's own cleanup job, so a query
  reaching further back returns a partial period rather than an error. Widening
  the reporting window means widening retention first.
- **Growth is bounded but has not been measured against free space.** The
  per-row bounds and the arithmetic are in `45-database.yml`, and the 30-day
  window lands in the low hundreds of megabytes. The database volume is
  **shared with another workload**, which is what made the original objection to
  these logs reasonable, and this role cannot see the volume's free space.
  Anyone with access to the cluster can close that in one look; until then the
  objection is answered in principle and unmeasured in practice.
