# hermes_agent

Deploys the **[NousResearch Hermes Agent](https://github.com/nousresearch/hermes-agent)**
— the self-improving **autonomous agent** — headless in a dedicated LXC on the AI
VLAN.

> This is **not** the `ollama` / `open_webui` (`hermes-infer` / `hermes-chat`) LLM
> *serving* stack. Those serve the Hermes-4 *model*; this role runs the *agent*,
> which uses that model (or any OpenAI-compatible endpoint) as its brain.

## Installation

This role ships as part of this repository (`ansible-proxmox-ai`) — no
separate installation. The role itself fetches and sha256-verifies the pinned
Hermes installer on the target, so the LXC only needs base connectivity and
apt.

## Usage

Run the role against its inventory group:

```bash
doppler run -- uv run ansible-playbook \
  -i inventory/hosts.yml playbooks/site.yml \
  --tags hermes_agent
```

Split into focused pages, each covering one concern — start with
[Overview](docs/overview.md) for what it does, key variables, and what is
not yet live-validated:

- [Overview](docs/overview.md) — what it does, installation, usage, key
  variables, group/invocation, not-yet-live-validated.
- [Operating profiles](docs/operating-profiles.md) — named agent identities,
  the decision rule for when to add one, and how they isolate credentials
  and workload.
- [Knowledge base and GitHub](docs/knowledge-and-github.md) — the llm-wiki
  RAG index, the autonomous GitHub docs-contributor, the nix-hermes content
  bundle, and GitHub issues/projects access.
- [Splunk](docs/splunk.md) — operational log shipping, search access, and
  the self-directed 24/7 SIEM monitor.
- [Recurring work](docs/recurring-work.md) — the plain-cron reframe (Kanban
  is ad-hoc/follow-up only now) and the script-fed Splunk triage digests.
- [Vikunja bridge and API](docs/vikunja-and-api.md) — the operator-board-drives-Hermes
  bridge and the inbound job-submission API.
- [Curriculum and watchdog](docs/curriculum-and-watchdog.md) — the graded
  five-job eval, the per-platform runner-enforced tool policy, and the
  brain-health watchdog.
- [Brain and MCP](docs/brain-and-mcp.md) — brain model selection, Context7
  live docs, and docs RAG search.

Browser Use is installed as its official CLI in the Hermes virtual environment.
It attaches to a loopback-only Chromium CDP service and is available through
Hermes's existing terminal toolset and the upstream `browser-use` skill; this
does not configure a Browser Use Cloud provider or credential.

See also [docs/HERMES_OPS.md](../../docs/HERMES_OPS.md) for the operations
runbook (cron fleet, memory, credentials, serving self-heal) — this README
covers the role's configuration surface; that doc covers running it.

## Built-in memory is off

Every config this role renders turns Hermes's built-in file memory off —
`memory_enabled: false` and `user_profile_enabled: false` in all branches of
`config.yaml.j2` and `config-profile.yaml.j2`. External Hindsight memory is
enabled by default for a profile that declares a `memory_bank_id`. Setting
`memory_enabled: false` on a profile selects `provider: builtin` and skips that
profile's Hindsight provider config; profiles without a bank also use the inert
built-in provider. This switch never turns built-in file memory on. A local
`MEMORY.md`/`USER.md` that an older deploy left in a
memory folder (`HERMES_HOME` for the default profile, `HERMES_HOME/profiles/<name>/`
for a named one) moves to `HERMES_HOME/retired-memory/<profile>/<file>.<UTC date>`
on converge; when the profile has a bank, its text is sent once to that bank
before the move. The move is idempotent, never deletes, appends `-1`, `-2`, ...
on a name collision, and check mode moves nothing.

## Slack delivery

| Destination | Messages |
| --- | --- |
| Agent home | Interactive replies, actionable work, and Hermes release digest |
| Splunk findings | New findings from Splunk analysis jobs; otherwise `[SILENT]` |
| Alert destination | Hermes and Donna cron failures, once per failure streak, using native failure delivery |
| Healthy or unchanged run | Bare `[SILENT]`; no heartbeat is sent |

Each agent resolves its own home channel. Splunk and alert destinations are
independently configurable, and the alert destination must include each app
that uses native failure delivery.

## Source guard

`hermes_agent_source_guard_enabled` defaults to `false`; while it is off, the
role creates no source record. When enabled, the role checks every managed
`SOUL.md`, `config.yaml`, and memory-provider config for the default and named
profiles before any managed file or scheduled-job write. Suffixes in
`hermes_agent_source_guard_exclude` opt paths out. The role records only each
managed path and its SHA-256 checksum in its existing managed-cron state
directory, in a root-owned mode `0600` file. A change that the role would
write exactly as it already exists is not drift, so changes made in git pass;
first runs record their files, and check mode reports without writing. Two
unchanged runs leave the record unchanged.

## Opt-in checks

Two tagged task files run only when their tag is named. A plain converge skips both.

- `--tags hermes_cron_doctor` runs `hermes cron doctor` and lists the tracker cron rows. It writes nothing and
  fails when the doctor finds an issue.
- `--tags hermes_soul_drill` appends one marked line to the live `SOUL.md` of
  `hermes_agent_soul_drill_profile`. It stands in for a dashboard edit.

The soul drill runs in three steps:

1. `--tags hermes_soul_drill` makes the edit.
2. `--tags hermes_profiles_env` must keep the edit and print its diff.
3. `--tags hermes_profiles_env -e hermes_agent_soul_overwrite=true` puts the pinned render back.
