# SearXNG Docker role

Deploys SearXNG as a single Docker Compose container serving a JSON web
search API for agents.

## Enabling

The role is gated by `searxng_docker_enabled` (default `false`): every task
is skipped while the gate is false, so tagged guests converge to a no-op
until it is set true. Enabling it also requires a secret key, supplied
through `bao_apps_secrets.searxng_secret_key` or the `SEARXNG_SECRET_KEY`
environment variable.

## Search API

`settings.yml` keeps only the engines listed in
`searxng_docker_engines_keep_only` and serves the `json` format alongside
`html`, so agents query `/search?q=<query>&format=json` on the published
port (`searxng_docker_port`, host port mapped to the container's fixed 8080).
