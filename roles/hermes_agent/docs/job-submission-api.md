# Job submission API

## Inbound job-submission API (sanctioned non-exec path)

The upstream `api_server` gateway platform, enabled when
`hermes_agent_api_server_key` is present (bao-first, `secret/ai/hermes`
`HERMES_API_SERVER_KEY`). It is the **sanctioned way to submit work to the
agent without touching the guest** — no `pct exec`, no SSH-in-and-run:

- `POST /v1/runs` — enqueue an agent run (`{"input": "<prompt>"}`),
  returns `202` + `run_id`; poll `GET /v1/runs/{run_id}` (or stream
  `/v1/runs/{run_id}/events`).
- `/api/jobs` — full cron-job CRUD (create/pause/resume/run), the REST
  equivalent of `hermes cron …`.
- `GET /health` — unauthenticated liveness (everything else requires
  `Authorization: Bearer <key>`; upstream refuses to start the platform
  keyless).

Traefik fronts it as `https://hermes-api.<subdomain>` (tofu ingress row;
port DRY from `service_ports.hermes_api`); the guest firewall scopes the
port to internal sources. Distinct from the webhook receiver below: webhooks
are pre-declared event triggers, this is arbitrary job submission. The
post-converge gate probes `/health` and asserts a keyless `POST /v1/runs`
is refused with 401.

Concurrency is capped (`hermes_agent_api_max_concurrent_runs`, rendered as
`gateway.api_server.max_concurrent_runs`): the brain is one shared serving
deployment the cron fleet already uses, so over-cap submissions get
`429 + Retry-After` at the door instead of stacking prefills on the GPU.
Upstream already provides per-run `cancelled` state and `POST
/v1/runs/{run_id}/stop`; idempotency keys and a priority queue on `/v1/runs`
are upstream feature gaps tracked as a build-out issue, not role config.
