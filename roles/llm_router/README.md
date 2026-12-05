# llm_router

Deploys a [LiteLLM](https://github.com/BerriAI/litellm) proxy — the LLM fabric's
single OpenAI-compatible front door — on each guest tagged `llm-router`. Native
install: a Python venv + systemd, config at `/etc/litellm/config.yaml`. Fronted by
Traefik at `https://llm.<subdomain>`; consumers select a tier purely by model alias,
so the backend topology is swappable with no app change.

## Installation

The role installs the dependency set from the hash-enforced
`files/requirements.txt` lock, generated from the Renovate-managed
`files/requirements.in` source.

Ships with this repo; no external install. Wired into
`playbooks/site.yml` against `llm_router_group` (guests tagged `llm-router` in the
tofu inventory). Tools come from the repo's Nix dev shell (`direnv allow`).

## The model registry (`llm-models.d/`, repo root)

**Every model name, alias, tier and enabled/servable state is written once — in
the repo-root `llm-models.d/` registry — and this role is a projection of it.**
`defaults/main.yml` derives its tier views (`llm_router_large_models`,
`llm_router_light_models`, `llm_router_openrouter_models`), its selector vars
(`llm_router_primary_model` / `_small_model` / `_routine_model`), the servable
set and the alias map from that file; `templates/config.yaml.j2` renders the
LiteLLM config from those views. Nothing in the role re-types a model id, and a
test fails the build if anything starts to.

Each entry keeps three names distinct on purpose — `client_model_id` (what a
caller sends), the provider-prefixed LiteLLM route string, and
`upstream_model_id` (what the backend serves) — so a rename on one side is never
silently a rename on the others. Topology stays here, not there: the registry
selects a backend symbolically (`tier`), and this role
owns the URLs, ports and bearer env names. See the registry's own header for the
full field reference.

Two fields are easy to confuse and must not be: `enabled` means the router
offers the id at all, `servable` means its backend is expected to answer for
it. The large tier is checked against its serving gate; the GPU tier is checked
against the inventory-backed guest's `/models` listing. Non-servable ids are
not alias targets.

Common edits:

| Change | Edit |
| --- | --- |
| Repoint the serving host | move `serving_role: primary` to another entry |
| Add/remove a consumer alias | that entry's `stable_aliases` |
| Add an OpenRouter model | one registry entry; reuse the provider credential |
| Repoint a role (`subagent`, `lead`, ...) | the Admin UI — not this file |
| Retire a model | `enabled: false` (or delete the entry) |

## Prompt management

See [prompt ownership and removal criteria](../../docs/LLM_ROUTER_PROMPTS.md).

## Trace accelerator values

Every deployment declares `model_info.accelerator`. The answering deployment
supplies the trace value on each attempt, including fallbacks.

| Value | Capability |
| --- | --- |
| `gpu-primary`, `gpu-secondary`, `mac-primary` | Local inference lanes |
| `cpu` | CPU inference |
| `cloud` | Remote provider inference |
| `agent` | Hermes agent endpoint; inference is counted on its inner router calls |

Lane token aggregation excludes `agent` to count inference once.
LiteLLM's native output-token counter exports the `accelerator` metadata label.

## Tiers (one proxy, multiple backends)

The router projects each physical backend once and exposes stable consumer
roles through aliases. See [LLM Router tiers](../../docs/LLM_ROUTER_TIERS.md)
for the backend map, routing behavior, and Pro6000 profile contract.
Model-specific request fields such as `enable_thinking` come from each registry
entry's `extra_body`; the template does not add model-family defaults.

## OpenRouter egress tier (optional, one provider key)

Registry entries with `tier: openrouter` register OpenRouter-hosted models under
their real upstream ids. Deliberate properties:

- **One OpenRouter API key for the provider.** Every OpenRouter registry entry
  references `OPENROUTER_API_KEY`; exact model ids and provider policy enforce
  access rather than model-specific credentials.
- **Inert until seeded** — an entry whose key is absent renders nothing, so
  the list is safe to extend before the key exists.
- **Opt-in only** — OpenRouter models are never chained into a fallback;
  consumers (Hermes, Open WebUI, workstation harnesses) must name the real
  upstream id to reach the SaaS egress.

Seeding OpenRouter is a one-time provider operation: mint a dedicated LiteLLM
key with its provider-side spend limit, store it as `OPENROUTER_API_KEY`, and
re-converge this role. The first explicit entry is `nvidia/nemotron-3-ultra-550b-a55b:free`
(rate-limited; NVIDIA logs prompts on the `:free` endpoint — never send
confidential material through it).

## The vLLM tier and the Hermes local GPU leg

Local model groups render per-tier deployment entries as described in
[priority tiers](../../docs/LLM_ROUTER_PRIORITY_TIERS.md).
The same loop carries `hermes-local`
entries: distinct Hermes-fallback-chain rungs over that same backend/URL/key,
not a second physical tier. A `context_window` is required because these ids
are absent from LiteLLM's catalog; without it, `max_input_tokens` is null,
pre-call checks are disabled, and oversized requests reach an undersized model
(the 2026-07-08 compress-death class). `allowed_fails`/
`cooldown_time` overrides on a `hermes-local` entry exist because busy is not
unhealthy: a merely-busy single GPU must not be cooled out of rotation the way
a real failure would be. Its `num_retries: 0` is the same idea — a
single-instance local leg is only ever accepting or rejecting, never worth
retrying, since a retry just re-queues behind the same busy box.

Candidate routes (`evals` key only) cover the Hermes and weak models.

## Retry and cooldown policy

`num_retries: 0`; default `retry_policy`: rate limit `0`, timeout `0`. Local
failures fall back; multi-member cloud groups retry 429s twice to reach another
member. The names the Hermes agents call (`llm_router_rate_limit_retry_names`)
retry a 429 `llm_router_hermes_rate_limit_retries` times first, each after the
upstream's `Retry-After`; no other name does. `allowed_fails: 2` parks a failing
member; `cooldown_time: 30s` delays re-probes. Per-error allowances are `1000`
for rate limits, to avoid cooling healthy busy members, and `100` for timeouts,
to park sustained failure storms. Source: `defaults/main/40-routing.yml`.

## Spend tracking (Redis)

`router_settings.redis_host`/`redis_port`/`redis_password` back LiteLLM's
provider spend tracking, and the `openrouter` `provider_budget_config` ceiling
renders **only** when Redis is configured (`tasks/assert.yml` fails the build
otherwise). Without a shared store, a multi-member pool would count only its
own spend, silently turning a stated ceiling into N times its real value and
resetting each member's counters whenever a config change triggers its rolling
restart — a control that reports a limit it does not hold is worse than an
absent one.

LiteLLM uses logical database 1 for router budget/cooldown state and database 2
for the shared cache/spend client. The response cache and spend features use
that client's separate LiteLLM key namespaces. The fast-subagent lock callback
was retired before this change, so this change adds no lock client or key and
cannot alter its semantics. Logical databases separate keyspaces but do not
provide separate credentials or failure domains.

Why `redis_port` renders as a literal int rather than `os.environ/`, and why
`fail_closed_budget_enforcement` is deliberately absent — moved to
[`docs/LLM_ROUTER_SETTINGS_SEED_MODE.md`](../../docs/LLM_ROUTER_SETTINGS_SEED_MODE.md#redis-spend-tracking-details).

Other uses: [`LLM_ROUTER_REDIS.md`](../../docs/LLM_ROUTER_REDIS.md).

## Model role aliases

Each physical backend has exactly one `model_list` deployment. Stable
consumer-facing role names are declared in the registry entry they point at
(`stable_aliases`), collected into `llm_router_model_group_aliases`, and rendered
as LiteLLM `router_settings.model_group_alias`. An alias carries no context
window, endpoint, or sampling configuration of its own, so changing the physical
model does not duplicate deployment settings — and because an alias is written
inside the entry it names, it cannot point at a model that is not in the
registry.

Only an alias on a **servable** entry renders this way. An alias declared
elsewhere — on an egress model, on a light-tier one — is a *role*, and roles
live in the database instead. See below.

## Roles: what lives in git, what lives in the database

Authority is split: the catalog (`llm-models.d/` → `config.yaml`) lives in
git and changes rarely; role targets (which model a caller-facing name
resolves to) live in the router database and the Admin UI owns them after
their first seed. The first seed is declared in
`defaults/main/55-roles.yml`; `tasks/seed-roles.yml` writes a role only when
the running proxy carries no deployment by that name, so an `initial`-mode
converge never overwrites a target edited in the UI — `rebuild` (below) is the
exception. Git owns every fallback ladder and rewrites it on each converge.

Full detail — the two rules a seeded fallback rung must satisfy, the
seeded `judge` and `recorder` roles and how each is scoped, and how to swap a
role by hand or through the Admin UI — moved to
[`docs/LLM_ROUTER_ROLES.md`](../../docs/LLM_ROUTER_ROLES.md).

## Editing ladders in the UI (`llm_router_seed_mode`, Vikunja 3316)

Settings other than `fallbacks` stay Admin UI-owned after first seed in `initial` mode.
Virtual-key model allowlists and MCP permissions follow Git on every
converge; `models_authoritative: false` keeps additive model extensions.
In `initial`, routes and attribution metadata remain UI-owned. Budgets
reconcile only in `rebuild`. See
[`llm_router_seed_mode`](../../docs/LLM_ROUTER_SETTINGS_SEED_MODE.md#same-contract-elsewhere).

- **`initial`** (default) — the converge seeds the full `router_settings`
  payload only the first time, when no row exists yet
  (`tasks/probe-router-settings.yml`, a read-only `psql` check —
  confirmed against an older release; recheck the endpoint after the proxy
  refactor). Later converges update only `fallbacks`.
- **`rebuild`** — DR / from-scratch reset. Every converge re-pushes the
  rendered file's full `router_settings` and recreates every declared role
  deployment, discarding the Admin UI values.
  Set it for one converge to restore the git-declared state, then set it
  back to `initial`.

The historical startup merge, UI write, and cross-pool propagation facts were
verified against an older LiteLLM release; a later release refactored proxy internals, so
revalidate those details before relying on them. They are documented in
[`docs/LLM_ROUTER_SETTINGS_SEED_MODE.md`](../../docs/LLM_ROUTER_SETTINGS_SEED_MODE.md).

## Virtual keys (`defaults/main/56-virtual-keys.yml`)

One key per caller, seeded from its own apps-domain secret. Naming rule: the
scope word for open-source repositories is `oss` (`github-actions-oss`,
`review-oss`, `github_actions_oss_llm_router_key`); the word "public" never
appears in a credential, path, variable or role name — a key so named reads as
if the key itself were public.

This proxy issues per-caller virtual keys. The `inference-direct-only` key
reaches the direct Pro6000 and Studio aliases and intentionally has no budget,
so repeated inference runs do not consume a caller's daily ceiling. Its source
remains the existing `apps/benchmark` field; it seeds only while that value and
at least one direct route are available.

## Untrusted request classification

Requests from untrusted keys are classified locally before routing. Text is
split into chunks of at most `llm_router_untrusted_classify_max_chars` (16,000
by default); every chunk must receive a `public` label. A non-public label,
classifier error, timeout, or more than
`llm_router_untrusted_classify_max_chunks` chunks (8 by default) refuses the
request. At most four chunks are classified concurrently.

MCP server IDs, tool allowlists, caller grants, OpenBao sources, and the OAuth
boundary are documented in
[LLM_ROUTER_MCP_GATEWAY.md](../../docs/LLM_ROUTER_MCP_GATEWAY.md).

## Subscription rung (chatgpt/ provider)

`codex-subscription` (`chatgpt/<llm_router_chatgpt_model>`, the ChatGPT
subscription over OAuth, `reasoning_effort: xhigh`) sits after the local rungs
in `review-private` and after the free external rungs in the other chat
ladders, always before any metered rung. `codex-api` (the same model on the
provider API key) is disabled in the registry, so it renders no rung; the paid
cloud rungs now end on `hermes-cloud-openrouter`.

Because the provider rotates refresh tokens single-use, exactly one router
node (`llm_router_chatgpt_holder`, by default the first `llm_router_group`
member by inventory name) holds the login file
`<llm_router_config_dir>/chatgpt/auth.json`. Every other router node stats the
holder's `auth.json` at converge and, when both the login file and the
`litellm-local-chatgpt-relay` virtual key are present, renders
`codex-subscription` as an `openai/` deployment forwarding directly to the
holder's router listener (`/v1`, never the pool URL). Without a holder login or
relay key, the rung is not rendered.

The pinned LiteLLM proxy refuses to start the device-code flow inside the running proxy.
Run a converge on the holder with `-e llm_router_chatgpt_login=true` to start
the authenticator outside the proxy, print the verification URL and device code
in the task output, and wait for `auth.json` to be written. Manual fallback on
the holder (shown with role defaults):

<!-- markdownlint-disable MD013 -->
```bash
sudo -u litellm env CHATGPT_TOKEN_DIR=/etc/litellm/chatgpt /opt/litellm-venv/bin/python -c "from litellm.llms.chatgpt.authenticator import Authenticator; Authenticator().get_access_token()"
```
<!-- markdownlint-enable MD013 -->

The Admin UI's SSO contract and API lockout path are documented in
[LLM_ROUTER_ADMIN_UI.md](../../docs/LLM_ROUTER_ADMIN_UI.md).

## Observability

What this proxy records, which record may be measured against, the health
endpoint contract, and the serving-share metric:
[docs/LLM_ROUTER_OBSERVABILITY.md](../../docs/LLM_ROUTER_OBSERVABILITY.md).

## Key variables (`defaults/main.yml`)

| Var | Default | Purpose |
| --- | --- | --- |
| `llm_router_registry_dir` | repo-root `llm-models.d/` | the model registry every model var projects from |
| `llm_router_api_port` | `service_ports.llm_router_api` | proxy listen port (no hardcode) |
| `llm_router_light_port` | `service_ports.llm_fast_api` | llm-fast / llm-light backend port |
| `llm_router_large_port` | `service_ports.ollama_api` | llm-large backend port |
| `llm_router_routing_strategy` | `simple-shuffle` | load-balancing across same-name deployments |
| `llm_router_seed_mode` | `initial` | `initial` full-seeds settings/roles once, then syncs Git fallbacks every converge; `rebuild` = DR full overwrite |
| `llm_router_rebuild_roles` | `[]` | `initial` mode: recreate these live roles from Git |
| `llm_router_master_key` | `env LLM_ROUTER_MASTER_KEY` (mandatory) | proxy master key |
| `llm_router_llm_large_bearer` | `env LLM_LARGE_BEARER_TOKEN` (mandatory) | llm-large bearer |

## Dependencies

- `tofu-proxmox` constants must expose `service_ports.llm_router_api` **and**
  `service_ports.llm_fast_api` (added by the parallel constants PR). Both are
  hard-required — a missing constant fails loud.
- Secrets `LLM_ROUTER_MASTER_KEY` + `LLM_LARGE_BEARER_TOKEN` are env-sourced
  (SOPS/Doppler) today; the OpenBao migration is a separate phase.
- `prisma` is required even with no database configured — why, moved to
  [`docs/LLM_ROUTER_SETTINGS_SEED_MODE.md`](../../docs/LLM_ROUTER_SETTINGS_SEED_MODE.md#prisma-without-a-database)
  alongside the other database-adjacent facts.

### Database (optional)

Set `llm_router_db_host` and the proxy attaches PostgreSQL for the **Adaptive
Router's learned quality estimates**; leave it empty and the router still
serves every request, it just forgets each restart. Scope, credentials and
retention — moved to
[`docs/LLM_ROUTER_SETTINGS_SEED_MODE.md`](../../docs/LLM_ROUTER_SETTINGS_SEED_MODE.md#database-optional)
alongside the seed-mode facts, since both describe the same database.

## Usage

```bash
env -u DOPPLER_PROJECT -u DOPPLER_CONFIG -u DOPPLER_ENVIRONMENT doppler run -- \
  ./scripts/run-ansible.sh playbooks/site.yml --limit llm_router_group --tags llm_router,ai
```

## Not yet live-validated

Verify on the first converge: (a) `litellm[proxy]` + the `otel` / `prometheus`
callbacks import cleanly in the venv; (b) the `llm-large` runner accepts the
bearer on `/v1`; (c) the same-name GPU/CPU deployment pair drains as intended
when the GPU box is stopped.
