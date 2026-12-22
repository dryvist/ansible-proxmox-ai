# SearXNG Docker role

Deploys SearXNG as a Docker Compose project serving a JSON web search API for
agents. Every engine request and image pull leaves through the forward proxy.

## Enabling

The role runs on guests tagged `searxng`; set `searxng_docker_enabled` to
`false` to skip every task. It requires a secret key, supplied
through `bao_apps_secrets.searxng_secret_key` or the `SEARXNG_SECRET_KEY`
environment variable; the role refuses to run enabled without one.

## Search API

`settings.yml` keeps only the engines listed in
`searxng_docker_engines_keep_only` (`use_default_settings.engines.keep_only`,
so every other upstream engine is dropped) and serves the `json` format
alongside `html`, so agents query `/search?q=<query>&format=json` on the
published port (`searxng_docker_port`, host port mapped to the container's
fixed 8080). Image proxying stays off.

## Limiter and health

SearXNG's limiter is off: it answers 429 to any client whose `Accept` header
lacks `text/html`, which is every JSON API client. The container carries a
health check on its own `/healthz` endpoint, and the play verifies `/healthz`
from the guest after the restart handlers settle.
