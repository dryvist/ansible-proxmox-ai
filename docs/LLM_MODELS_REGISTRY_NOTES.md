# LLM Model Registry — per-entry notes

Incident history and selection rationale for individual entries in
`llm-models.d/`, split out for the same reason
[LLM_MODELS_SCHEMA.md](./LLM_MODELS_SCHEMA.md) was: the registry is pure data
under a per-file token budget, and changing one model's window should not mean
reading five unrelated write-ups first. The schema doc says what a **field**
means; this one says why an **entry** looks the way it does. Add the note here
and leave a one-line pointer at the entry — never the reverse.

## Current Mac primary (`mlx-community/Qwen4-35B-A3B-oQ6e-mtp`)

The large-model registry marks this MLX model as the local primary. Its stable
consumer aliases and `serving_role: primary` are declared on the registry entry;
the Mac serving catalog supplies runtime limits.

## The canonical role map (`dryvist.homelab.llm_roles`)

Which models the Macs serve, each model's concurrency and each role's egress
(`none`, `estate`, `zdr`, `any`) come from the shared role map, loaded as
`llm_roles` by `tasks/registry.yml`. The `llm_router_primary_model`,
`_routine_model`, `_small_model` and `_ocr_model` selectors read it
(roles `best`, `fast`, `small`, `ocr`). The Mac entries in `llm-models.d/`
stay plain data, and `tasks/assert-llm-roles.yml` fails the converge when they
differ from the map. `tasks/assert-egress.yml` fails it when a role chain
reaches past its egress value: `none` is Mac-local rungs, `estate` adds the
home-lab serving tiers, `zdr` adds rungs with an asserted ZDR flag (or rungs a
`zdr_only` key holding the role never carries). The `recorder` role is
`estate`: the GPU rung, then the Studio fast model, message logging off.
`goal-judge` remains a synonym alias for one release; the judge is the `judge`
role. The Mac and GPU primary entries each use the Qwen4 model for their local serving tier.

## GPU primary (`qwen4-35b-a3b-ud-q6-k-xl`)

The GPU registry routes this model on the `llama_cpp` engine through the
`qwen4-35b-a3b-ud-q6-k-xl` profile. The registry keeps the public model ID,
artifact, route group, and serving state; the role profile carries runtime
limits and the artifact registry carries model bytes and quantization.

## The small tier (`mlx-community/Qwen3.5-9B-MLX-4bit`)

`goal-judge` points here, and it is a first-class entry rather than an alias
target because an alias with no `context_window` falls through the `"*"`
wildcard to a null `max_input_tokens` and compresses its caller to death.
32768 is the small-cache tier figure, matching the swap flags it loads under.

It is the only model that may differ from the primary (user decision
2026-07-28 — concurrency belongs to the largest accurate model, the small tier
stays cross-family to it, which is also what an LLM judge should be). The judge
runs here and NOT on the worker's model: same-model judging is self-preference
bias by construction, and it also made worker and judge contend for one serving
slot.

**Corrected 2026-08.** This entry used to be described as "always up for the
judge". Measured live against the deployed serving host and it is false — the
deployed llama-swap config (nix-ai `modules/mlx/llama-swap-topology.nix`) pins
the warm models resident (ttl=0) and holds THIS model as the evictable
swap-class member (ttl=900), the opposite of what was claimed. Measured
cold-load after eviction: ~79s, which exceeds
`hermes_agent_kanban_goal_judge_timeout_seconds` at its former 60s value — see
the goal-judge comment in `roles/hermes_agent/defaults/main/60-kanban-dispatcher.yml`
for the full incident and the precondition for using this model as the judge
target again.

## OptiQ-4bit (`mlx-community/Qwen3.6-35B-A3B-OptiQ-4bit`)

The agentic-bench-winning brain (`ai_default_model`, `group_vars/all/`). A first-class
entry — NOT passthrough — so the default model carries an explicit
`max_input_tokens`: the wildcard `"*"` entry sets none, and a null there makes
consumers fall back to a near-zero context guess and compress every request to
death.

**`extra_body.repetition_penalty` is the anti-repetition-loop fix.** In long
agentic sessions this brain re-emitted the same tool call dozens of times per
turn; the clean agentic bench and the looping sessions differ only in
sampling. A gentle 1.05 penalty taxes verbatim re-emission while preserving
tool-call JSON validity; `extra_body` carries it through to the model server.
`temperature` is deliberately NOT pinned (0.7 restates the engine fallback);
if 1.05 proves insufficient, next match the clean bench's sampling
(temperature ~1.0, `presence_penalty` 0.0) in that same `extra_body`.

**`standby`**: OptiQ is the agent brain and the only brain that stays resident
beside the shard, so it is the entry that gets a same-id failover sibling when
a standby backend exists. Inert by default — see the standby var block in
`roles/llm_router/defaults/main/` for the dedicated-port topology and the
wired-ceiling safety gate.

## Egress and cloud-routing entries

The OpenRouter egress tier, Hermes local-first value routing (the
`hermes-cloud-*` cost table), the Hermes local GPU leg's place in that
chain, and the free OpenRouter preset moved to
[LLM_MODELS_EGRESS_NOTES.md](./LLM_MODELS_EGRESS_NOTES.md) to keep both
files under the repo's per-file token budget.

## The OCR tier (`mlx-community/GLM-OCR-bf16`)

The entry is registered and switched off. With `enabled: true` the router
offers the name `ocr`, and document upload reads its pages with this model
instead of the primary model (`open_webui_docling_vlm_model`).

- It reads text from a picture and is not a chat model. No `llm_router_*_model`
  selector reads `serving_role: ocr`.
- Send the picture without text and with temperature 0. The model server adds
  the model's own prompt.
- The Mac model server loads it on the first request, next to the primary model.
- The shared catalog caps the context at 16384 tokens. Page images use many
  tokens, and a truncated page looks like a short, valid answer.
- `servable: true` rests on returned text for 40 test pictures, not on a model
  listing. The comparison with other OCR models is in the GLM-OCR dossier in
  `homelab-contracts`.
