# SearXNG Docker role

Deploys SearXNG as a Docker Compose project serving a JSON web search API for
agents, alongside the Valkey sidecar its rate limiter requires.

## Enabling

The role is gated by `searxng_docker_enabled` (default `false`): every task
is skipped while the gate is false, so tagged guests converge to a no-op
until it is set true. Enabling it also requires a secret key, supplied
through `bao_apps_secrets.searxng_secret_key` or the `SEARXNG_SECRET_KEY`
environment variable; the role refuses to run enabled without one.

## Search API

`settings.yml` keeps only the engines listed in
`searxng_docker_engines_keep_only` (`use_default_settings.engines.keep_only`,
so every other upstream engine is dropped) and serves the `json` format
alongside `html`, so agents query `/search?q=<query>&format=json` on the
published port (`searxng_docker_port`, host port mapped to the container's
fixed 8080). Image proxying stays off.

## Rate limiter and health

`server.limiter` is off: this instance is a private API for agents only, and
the limiter's bot detection rejects ordinary API clients whose Accept header
lacks `text/html`. The Compose project still runs the Valkey sidecar
(`searxng-valkey`, pinned by tag and digest, ping health check, and the app
container waits on it via `depends_on.service_healthy`), keeping the
limiter's data store wired for any future re-enable. Its entrypoint runs as
root to chown the data directory and drop to the valkey user, so it keeps
exactly the four capabilities that needs. Both containers carry health
checks — the app on its own `/healthz` endpoint — and the play verifies
`/healthz` from the guest after the restart handlers settle.
