# LLM Model Registry Schema

Field reference for `llm-models.d/` (the fabric's model identity and routing
source — see that file's own header for why it exists and what derives from
it). Per-model numeric limits usually come from the shared
`dryvist.homelab.llm_model_catalog` from homelab-contracts and are projected
into the router registry at load time. An entry may explicitly override a
supported catalog limit when the provider's documented cap differs from the
shared catalog. Moved out of the yml to keep the data file under the repo's
per-file token budget; this schema is documentation, not data.

A model name written twice is the defect class the registry exists to
remove: on 2026-07-28 every consumer alias in the router pointed at
something the serving host does not serve (four simultaneous live 404s),
precisely because the alias map and the serving host's enabled set had no
shared definition.

The registry itself is pure data on purpose — no Jinja, no host/port/URL
literals, no secrets. That is what lets it parse standalone with any YAML
reader, so CI can generate the published alias contract
(`scripts/generate_servable_aliases.py`) from it without an Ansible run.
Anything topology-shaped (base URLs, ports, bearer env names) stays in
`roles/llm_router/defaults/`, selected symbolically by `tier`.

```text
Required on every entry:
  client_model_id   What a caller sends. Rendered as the LiteLLM
                    `model_list[].model_name`. This is the ONLY name a
                    consumer may use besides a stable alias.
  upstream_model_id The id the backend itself serves. Written explicitly even
                    where it currently equals client_model_id: the two are
                    independent naming decisions, and collapsing them is how a
                    rename upstream silently becomes a rename for callers.
  provider          LiteLLM provider prefix — `hosted_vllm` (vLLM-compatible
                    GPU backends), `openai` (other local OpenAI-compatible
                    backends, and the provider's own API), `auto_router`,
                    `anthropic`, `dashscope`, `gemini`, `openrouter`,
                    or `chatgpt` (the subscription over OAuth; no key field
                    resolves for it — a per-node login file credentials it).
  tier              `local-large` | `light` | `cpu-moe` | `cpu-9b` | `vllm` |
                    `opencode` | `hermes-router` | `hermes-cloud` |
                    `openrouter` | `freellmapi` | `auto-router`. Selects
                    the deployment shape; `auto-router` entries are complexity
                    routers that pick a tier group per request; light entries
                    become two same-name deployments (GPU + CPU standby);
                    cpu-moe and cpu-9b each become two same-name deployments
                      against the CPU pool instances (warm + scaled).
                    `opencode` is a subscription tier: deployments render
                    zero per-token costs unless the entry declares a rate,
                    which prevents LiteLLM's built-in model prices from
                    accounting flat-rate usage. Deployment order comes from a
                    role default, never a registry field.
  catalog_profile   Optional name of a backend profile on the resolved
                    catalog entry. Selects backend-specific numeric limits;
                    the profile name is identity metadata, never a local copy
                    of the limits.
  catalog_aliases   Optional shared-catalog model names used only to resolve
                    this entry's catalog projection when its client and
                    upstream ids differ from the catalog id. Does not create
                    a router route or model alias.
  enabled           false removes the entry from the rendered config entirely.

Optional:
  enabled_var         Role input name that supplies the enabled state.
                      `llm_router_4080_profiles_enabled` defaults to false;
                      enabling it admits the small lane only after the existing
                      `probe_before_render` model listing and one-token completion
                      probes pass. HTTP 200 with a choice is required.
                      Studio shared candidates use the same load-and-serve gate;
                      failed or unreachable lanes are excluded and reported.
                      Primary selectors and aliases resolve to a surviving,
                      context-backed local chat deployment after exclusion.
                      An empty local chat candidate set rejects convergence.
  replace_pending     true keeps a self-hosted entry rendering while the shared
                      policy denies its weights, until a replacement passes
                      dossier and eval. The deny record must state the upstream
                      date. Stale marks fail the real-policy contract.
  lifecycle           `old` records a superseded model identity for history.
                      It has no render effect, but an OLD entry MUST also have
                      `enabled: false`; the registry/render parity test
                      enforces that it is absent from every rendered route.
  subscription        true marks a flat-rate rung with no per-token price that
                      is NOT free. On `hermes-cloud`, it must agree with
                      `price_class: subscription` and joins the subscription
                      segment. The marker records provider identity; routing
                      reads `price_class`.
  price_class         `free` | `paid` | `subscription`. Required on every
                      `hermes-cloud` entry with `route_group`, including
                      disabled entries. It defines routing segments without
                      depending on whether an accounting rate is present. The
                      `subscription` marker, when present, must agree with
                      this value; missing or unknown classes fail an assertion.
  benchmark_only      true keeps the rendered route out of shared fallback
                      ladders and every virtual-key model scope. It remains
                      available to the router administrator for an explicit
                      benchmark call.
  tags                claude-setup-only marks a route for the claude-setup
                      key only; other keys, shared key scopes and fallback
                      ladders exclude it.
  route_rank          Integer order within a `hermes-cloud` route group.
                      Required with `price_class`; use gaps of ten for
                      insertions. The existing `order` field orders deployments
                      of the same capability and does not order route members.
  review_private_only true keeps a credentialed deployment out of shared
                      fallback ladders and broad key scopes; only the
                      review-private role can widen its CI key to that group.
  mode                model_info.mode override (`responses` for a
                      Responses-native model; default `chat`).
  reasoning_effort    Forwarded as litellm_params.reasoning_effort (hermes-cloud
                      tier); the Responses path accepts none|minimal|low|
                      medium|high|xhigh.
  cache_control_injection_points
                      Optional list forwarded to hermes-cloud litellm_params.
                      Each entry targets a message by role or index and
                      injects Anthropic cache control; LiteLLM 1.114.1 accepts
                      location: message with role: system or index: -1 for
                      the trailing message.
  litellm_model_name  Explicit override for `litellm_params.model`. Omitted
                      everywhere today because the value is STRUCTURALLY
                      composed as `<provider>/<upstream_model_id>` — it is a
                      derivation, not a third independent name. Set it only
                      when a backend needs a LiteLLM route string that is not
                      that composition.
  route_group         Optional caller-facing model group shared by equivalent
                      provider deployments. Used by Hermes cloud value groups;
                      the registry parity check treats it as the rendered name.
  servable            The serving host will actually answer for this id.
                      DISTINCT FROM `enabled`, and conflating them is a real
                      outage: the serving host serves only the models its own
                      config enables, and every other catalogued model is
                      demoted to `disabledModels` and returns HTTP 404 — not a
                      degraded answer, no answer. `enabled` means "the router
                      offers it"; `servable` means "the backend serves it".
                      Alias and fallback targets must be servable. NOTE
                      servable does NOT mean pre-loaded or residency-pinned:
                      the small tier is servable and still evictable
                      (ttl=900), with a measured ~79s cold load.
  serving_role        `primary` | `routine` | `small` | `cluster` | `ocr`. Names the
                      role this entry serves in. Repointing the serving host
                      is a move of this one field: `primary` is what the
                      consumer aliases and the fabric's selector vars follow.
                      `routine` names the second warm model on a host that
                      holds more than one — no selector reads it today, and it
                      exists so the invariant below stays exact. `ocr` is the
                      vision-language document tier, reached by image content
                      parts rather than by a selector var; it is named for the
                      same reason `routine` is, so the invariant holds.
                      INVARIANT: servable if and only if serving_role is set.
                      Both halves are load-bearing — a servable entry with no
                      role is a model nothing can name, and a role with no
                      `servable` is a selector pointing at a 404.
                      tests/hermes_agent/test_goal_mode_contract.py enforces
                      it.
  stable_aliases      Consumer-facing role names for this entry, rendered into
                      `router_settings.model_group_alias`. HARD RULE (AGENTS.md):
                      an alias carries ZERO deployment configuration and never
                      becomes its own model_list entry — duplicating a physical
                      entry's context_window/extra_body/api_base under a second
                      name silently drifts from the real backend every time the
                      model changes (root cause of the #1004 diagnosis cost).
  extra_body          Sampling parameters forwarded to the backend verbatim.
  embedding           light tier only — marks the entry as an embeddings group.
  standby             large tier only — also render a same-id, same-window
                      failover deployment when the role has a standby backend
                      URL configured.
  input_cost_per_token / output_cost_per_token
                      Optional accounting metadata projected from LiteLLM's
                      `model_prices_and_context_window.json` at the package's
                      pinned tag. The controller fetches it at converge time;
                      HTTPS egress to `raw.githubusercontent.com` is required,
                      or set `llm_router_price_map_rates_file` to a local JSON
                      snapshot. These fields are not routing facts and must
                      not be typed into the registry. Route preference uses
                      `route_rank`; price class uses `price_class`. Missing or
                      zero upstream rates are omitted rather than rendered as
                      zero. OpenCode subscription deployments render explicit
                      zeros when the entry has no rate and preserve declared
                      values.
  credential_env      One provider-level environment variable:
                      `OPENROUTER_API_KEY`, `GEMINI_API_KEY`,
                      `DASHSCOPE_API_KEY`, `OPENCODE_API_KEY`, or another
                      provider key field. REQUIRED,
                      together with key_field, on every entry of a
                      credential-gated tier (`opencode`, `hermes-cloud`,
                      `openrouter`, `freellmapi`). The env, probe and
                      role projections read both fields bare off the entry;
                      there is no per-tier default to fall back on, so an
                      entry missing either fails the render rather than
                      inheriting another tier's key.
                      tests/hermes_agent/test_goal_mode_contract.py enforces
                      the requirement.
  key_field           Provider-level field in the provider's OpenBao KV path.
                      Multiple models for one provider deliberately share it;
                      model access is constrained by model_list and policy.
  api_base            Optional explicit provider-region endpoint. Hermes uses
                      this when an endpoint is a public registry value.
  api_base_field      Optional field name holding the provider endpoint.
                      Resolved from `bao_local_llm_secrets` first, then the
                      same-named environment variable. An entry with this field
                      renders only when the resolved endpoint is non-empty.
                      Keep endpoint values out of the registry.
  model_info          Optional mapping of additional LiteLLM `model_info`
                      fields. The cloud template merges these fields into its
                      generated metadata; avoid keys already generated by the
                      role. LiteLLM preserves custom fields for `GET /model/info`.
                      Provider credit-unit metadata is informational and does
                      not supply per-token accounting rates. `plan_credit_*`
                      fields are denominated in plan credits. They must never
                      be combined with dollar costs in dashboards or budgets;
                      credit spend comes from the provider's plan usage source,
                      not the router.
  catalog_limit_overrides  List of catalog-backed numeric fields explicitly
                      overridden on this entry. Currently supports
                      `context_window` and `max_output_tokens`. Every listed
                      field must also have a value on the entry; unlisted
                      limit fields stay projected from the shared catalog.
  monthly_budget      Deployment-level monthly USD ceiling, backed by Redis.
  max_budget          Optional deployment-level USD ceiling, backed by Redis.
                      Pair with budget_duration for a non-monthly period.
                      A flat-rate subscription can retain this ceiling without
                      token rates; usage-based enforcement depends on available
                      accounting metadata and is not provider billing.
  budget_duration     LiteLLM period for max_budget (for example `1d`).
  rpm / tpm           Per-deployment request and token ceilings. Omitted
                      values use the tier default, except on a subscription
                      entry, which then has no router-side rate or
                      concurrency limit and relies on its provider's.
                      Subscription-specific ceilings belong beside that model.
  hints               How a DELEGATING AGENT should choose this entry, projected
                      verbatim into `model_info.hints` and read from the live
                      router (`GET /model/info`) — never from this file. It
                      exists so a skill can pick a tier without writing a model
                      id into prose, which is the duplication this registry
                      removes. Optional; an entry without it is chosen on price
                      and context alone. Vocabulary is CLOSED, because consumers
                      match on the value and an undocumented one silently
                      matches nothing (pinned by
                      tests/llm_router/test_registry_hints_projection.yml):

                        speed     `quick` | `moderate` | `slow` — decode class AS
                                  SERVED HERE, not the model's reputation.
                        quality   `routine` | `strong` | `frontier`.
                        best_for  Free-form subtask labels a caller matches
                                  against, e.g. summarize, extract, classify,
                                  judge, code-edit, review, reasoning, ocr,
                                  long-context.
                        caveats   Measured failure modes, not warnings in
                                  general: a model that only tool-calls
                                  reliably in one stream, one that needs
                                  specific sampling, a free tier that retains
                                  prompts, a serial backend.
                        measured  `{ tok_s, date, source }` — the evidence
                                  behind `speed`, dated so a reader can see how
                                  old it is. Directional, never a promise.
```

Projected from the shared model catalog unless listed in
`catalog_limit_overrides` on the registry entry:
  context_window      Effective serving window, not native model metadata.
                      Renders as model_info.max_input_tokens and, when no
                      explicit output cap exists, max_tokens. A light-tier
                      CPU failover sharing a model name with a vllm-tier entry
                      uses the backend's admission-budget-capped window so all
                      deployments in the group agree.
  max_output_tokens   Maximum advertised output for the deployment.
  max_parallel_requests  Per-model admission ceiling. Serving roles and router
                      templates read the same catalog field.
  request_timeout / stream_timeout  Per-model attempt bounds. Local router
                      guards may cap a catalog value at the shared local
                      policy ceiling.
  queue_size and backend profile fields  Serving-specific queue, timeout,
                      prefill, decode, sequence, cache-block, swap, and
                      cache-memory values are under the catalog entry's
                      backend profile. Entries with `catalog_profile` project
                      that profile; other entries use root limits.

The router loader fails if an entry does not resolve to exactly one catalog
entry or its `catalog_model` target is absent. CI rejects limit keys without a
matching `catalog_limit_overrides` declaration, then checks the rendered
registry projection against the shared catalog.
