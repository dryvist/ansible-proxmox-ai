# Cron fleet

Schedules are UTC (`hermes_agent_timezone: UTC`). Everything below is defined
in `roles/hermes_agent/defaults/main.yml` — this doc restates it and can drift,
so **the defaults file wins on any disagreement**.

## Recurring reports are plain cron jobs, not Kanban cards (native-cron reframe)

Issue #83 moved recurring work off long-lived agentic cron sessions (state
accumulated between runs; corrupted compression bookkeeping crash-looped the
`splunk-*` jobs, INC-17120) onto a two-layer Kanban design: a script-only
enqueuer cron created one card per slot, and the board engine dispatched each
in a fresh worker session. That fixed the state-leak, but the enqueuer itself
became a silent-failure hazard: the worker had to run `hermes kanban archive`
as its own last action to free its idempotency key for the next fire, and
skipping that step for any reason (model forgets, a runtime cap killing the
process, any flake) left the key claimed forever and the job silently dark —
`hermes kanban complete` transitions `running/ready -> done`, never
`archived`, and no atomic native alternative exists.

The reframe underneath that: a recurring **report** (digest, sweep, status
check) was never a discrete unit of work a human expects to see tracked to
completion on a board — it's a scheduled broadcast. So every recurring report
is now a plain `hermes cron create` job whose prompt is delivered straight to
Slack (`--deliver`), reconciled by the *existing* `tasks/reconcile_direct_cron.yml`
mechanism (`hermes_agent_direct_cron_jobs`) — no new machinery. Each prompt
keeps its retrieval-first shape verbatim: recall a named memory key at start,
act only on the delta, reply `[SILENT]` if nothing changed, save the updated
fingerprint back to the same key at the end — the gateway's native
`[SILENT]`/`NO_REPLY` marker suppresses delivery, so a quiet run posts nothing.

All 18 pre-reframe cards, docs-sync included, are now direct-cron jobs — see
"Real semantics `hermes cron create` cannot express" below for what that cost:

| Job | Schedule (UTC) | Deliver |
| --- | --- | --- |
| `homelab-ai-fabric-status` | `4 8-22 * * *` | Agent home; silent when healthy |
| `hermes-nightly-wiki` | `0 2 * * *` | Agent home (paused, wall clock) |
| `daily-summary` | `0 12 * * *` | Agent home |
| `zammad-review` | `41 */2 * * *` | Agent home (disabled; a converge removes an installed copy, or pauses it where direct-cron reconcile is skipped) |
| `splunk-triage` | `7 * * * *` | Splunk findings (paused, wall clock) |
| `splunk-security` | `22 */6 * * *` | Splunk findings (paused, wall clock) |
| `splunk-parsing` | `37 2 * * *` | Splunk findings |
| `splunk-deepdive` | `11 3 * * *` | Splunk findings |
| `llm-stats-hourly` | `54 * * * *` | Splunk findings |
| `github-triage` | `26 */6 * * *` | Agent home |
| `bot-pr-triage` | `43 */6 * * *` | Agent home |
| `review` | `0 */8 * * *` | Agent home (paused, wall clock) |
| `anomaly-hunt` | `13 */12 * * *` | Agent home (paused, wall clock) |
| `backlog-sweep` | `41 */4 * * *` | Agent home (paused, wall clock) |
| `repo-scorecard` | `19 9 * * 1` (weekly) | Agent home (paused, wall clock) |
| `docs-study` | `43 5 * * *` | Agent home |
| `ai-news` | `19 0,12,16,19 * * *` | Agent home |
| `daily-innovation` | `47 6 * * *` | Agent home |
| `app-seeding` | `53 7 * * *` | Agent home |
| `release-watch` | `17 12 * * *` | Agent home |
| `promotion-drift` | `33 13 * * *` | Agent home |
| `fleet-health` | `3 10 * * 1` (weekly) | Agent home |
| `docs-sync` | `13 8 * * 1` (weekly) | Agent home |
| `self-audit` | `29 3,15 * * *` | Agent home |

`llm-stats-hourly` is open-ended. It finds its own sources, posts every hour,
and keeps what it learns in the Splunk bank under the `llm-stats:` key prefix.
Its prompt treats reactions and thread replies on its posts as feedback; the
Slack requirements are in `44-slack-and-status-cron-vars.yml`.

Every job is additionally **capability-gated**: all require the Slack bot
token, app token and home channel; the `splunk-*` jobs also require
`hermes_agent_splunk_monitor_enabled` and the Splunk MCP URL. A job whose gate
is false is never created — the role runs inert, never errors.

The home destination is resolved for each agent identity. Splunk-analysis
findings use the configured Splunk destination, and the release digest uses
the agent home channel. Hermes execution failures use the native
`--failure-deliver` target; a failed cron posts once per job and error, then
stays quiet for the routine repeat floor, and the failure rollup names each
failing job at most once in that window. A healthy,
unchanged, or no-change run ends with bare `[SILENT]`. No destination receives
a heartbeat.

`docs-sync` was initially kept as the one surviving Kanban card, with a
**per-run** (not stable) idempotency key to solve the enqueuer's archive
problem deterministically. That solution was correct but unnecessary: the
operator's rule settles it upstream — Kanban is not for repetitive scheduled
work, and docs-sync runs weekly on a fixed schedule, so it is cron by
definition. `hermes_agent_kanban_cards` no longer exists at all; the board
keeps doing what it is actually for — ad-hoc work, and the follow-up cards
these cron jobs file via `kanban_create` (`review`'s gap follow-ups,
`anomaly-hunt`'s findings, `ai-news`'s actionable items).

**Real semantics `hermes cron create` cannot express**, verified against the
live CLI's own `--help` (not assumed) and, for the profile finding, against
`cron/scheduler.py` itself: profile/`assignee` selection — no `cron create`
flag exists, so the 7 jobs that had a real profile (2 → `homelab-admin`:
`daily-status`, `zammad-review` (disabled; a converge removes an installed
copy, or pauses it where direct-cron reconcile is skipped); 5 → `splunk-admin`:
`splunk-triage`,
`splunk-security`, `splunk-parsing`, `splunk-deepdive`, `anomaly-hunt`) get a
per-job `HERMES_HOME` override instead (`hermes_home:` on the item,
`reconcile_direct_cron.yml`). That alone is not sufficient: `hermes cron`'s
ticker runs IN-PROCESS inside whichever gateway registered the job — only the
default profile's gateway (`hermes-gateway.service`) runs persistently, so a
job registered under a named profile needs its own trigger. `hermes cron
tick` ("run due jobs once and exit") is the native one; a `*/5 * * * *`
crontab entry per profile (`hermes_agent_profile_cron_tick_timeout`) fires it,
which provides an additional outer ceiling for those 7 (`timeout <duration>`
wraps the whole tick invocation — a per-tick cap, not strictly per-job, since
more than one due job can land in the same 5-minute window). Every agentic cron
conversation, including the default gateway's in-process jobs, is separately
bounded by the role's monotonic aggregate wall clock. That is independent of
upstream `HERMES_CRON_TIMEOUT`, which resets on API/tool/stream activity.
Script-only jobs retain their separate native script timeout.
`max_retries` (the failure-limit circuit breaker) has no `cron create`
equivalent either and is not restored — an accepted, documented loss.

`tasks/main.yml` actively *removes* the superseded per-card enqueuer crons
(`hermes_agent_superseded_kanban_enqueuer_cron_names`, the old `<job>-enqueue`
names plus `kanban-enqueue-safety-net`) and *pauses* (not deletes) the three
`-v2` direct-cron jobs the reframe replaces 1-for-1
(`zammad-incident-review-v2`, `github-org-triage-v2`, `daily-operator-summary-v2`),
so a guest converged mid-migration does not double-fire.

## What a failed run posts (and when)

Upstream wraps every delivered run in a `Cronjob Response:` header and a
"To stop or manage this job" footer; the role turns that off
(`cron.wrap_response: false` in `config.yaml`). The native
`--failure-deliver` setting sends Hermes execution failures to the configured
alert destination. Upstream keys each failure ping on an incident of job +
error signature and withholds repeats for `cron.failure_repeat_alert_hours`,
which the role sets from `hermes_agent_alert_routine_repeat_minutes` (24h). The
role's `patches_cron_incident_signature.yml` masks long numbers in that
signature, so a failure naming a changing count (a context overflow's token
count) stays one incident. Script-fed failures declared with
`[ISSUES]` use the same first-failure rule, and the rollup has no unchanged-set
heartbeat.

## Script crons (`--no-agent --script`)

These carry no LLM in their fact path, which is why the digests among them
survived the fabrication incidents: the script gathers the numbers and its
stdout is delivered verbatim.

| Cron | Schedule (UTC) | Script | Delivery |
| --- | --- | --- | --- |
| `splunk-status-digest` | `52 7-23 * * *` | `splunk-digest.py` | Splunk findings |
| `kanban-digest` | `9 * * * *` | `kanban-digest.py` | Agent home |
| `splunk-error-digest` | `37 * * * *` | `splunk-error-digest.py` | Splunk findings |
| `splunk-security-digest` | `22 */6 * * *` | `splunk-security-digest.py` | Splunk findings |
| `cron-failure-rollup` | `7 * * * *` | `cron-failure-rollup.py` | Alert destination |

`splunk-status-digest` runs on waking hours only. A fully quiet run goes
`[SILENT]`; new findings and active critical conditions still post.

`cron-failure-rollup` reads every store's `jobs.json` and posts one message
naming each job whose last run failed, grouped by cause (wall-clock, budget,
auth, upstream-5xx, context-overflow, ...). A post names only jobs not already
reported within the routine repeat floor (24h) and counts the rest as "already
reported"; it posts one all-clear when the set empties.

`kanban-digest` is the master board report: it reads `kanban.db` read-only and
says what every card did since its own previous run. It is deliberately
excluded from `hermes_agent_seeded_cron_names` because it is what tells you the
board is wedged. It ticks hourly (`hermes_agent_kanban_digest_interval_minutes`,
60). A run with **nothing** to report (no completion, failure, retry or
overrun) goes `[SILENT]` with no heartbeat. Real board activity and degraded
reads remain visible.
Every delivered post carries a stuck line — cards unsettled for more than 48
hours, by status, with the age of the oldest — so a blocked pile is read as
"44 blocked, oldest 9d" rather than a count that never changes. The
stalled-board alarm follows an escalate-then-quiet ladder: it posts when the
streak reaches its threshold, at three times it, then once a day, and posts
one all-clear when the board drains again.

`splunk-error-digest` and `splunk-security-digest` cluster events by **error
signature** — the raw line with timestamps, pids, IPs, hex ids and numbers
normalised out — not by host/sourcetype volume. One fault on thirty machines is
one line naming its blast radius, rather than thirty lines of counters.

> **The MCP drops `earliest`.** `splunk_run_query`'s `earliest` argument is
> ignored by the Splunk MCP server: the same query returns byte-identical
> results for `-1h`, `-24h` and `-7d` (verified live 2026-07-28). The triage
> digests therefore write their window **inline in the SPL**, where Splunk
> applies it. Any new job that relies on the argument alone will silently report
> a ~24h figure under whatever heading it claims.

## Agentic direct-deliver digest crons

`hermes_agent_direct_cron_jobs`, reconciled by `tasks/reconcile_direct_cron.yml`.
Each is *agentic* — the gateway runs the prompt and delivers the model's final
response straight to Slack — with prompt bodies pulled from the pinned
`ai-llm-prompts` catalog (`prompt_file`). The Slack channel is never hardcoded:
it comes from `HERMES_SLACK_DIGEST_CHANNEL`, and the whole reconcile loop is
skipped (with a loud warning) when that is unset.

**Three of the nine are enabled** (was four; `splunk-parsing-quality-v2`
retired 2026-08-01). The rest are retired or superseded, and are explicitly
`cron pause`d by `tasks/main.yml` — declaring `enabled: false` alone does
*not* stop a job already running on the guest (see
`tests/hermes_agent/test_retired_direct_crons.py`, which makes that pairing
mandatory rather than remembered).

| Job | Schedule (UTC) | Enabled | Note |
| --- | --- | --- | --- |
| `zammad-incident-review-v2` | `9 13 * * *` | yes | |
| `github-org-triage-v2` | `26 8 * * *` | yes | |
| `daily-operator-summary-v2` | `31 12 * * *` | yes | |
| `splunk-parsing-quality-v2` | `17 3 * * *` | no | 2026-08-01: replaced by `splunk-parsing` card (stale `index=network`, no dedup) |
| `splunk-security-lens-v2` | `22 */6 * * *` | no | superseded by `splunk-security-digest` |
| `splunk-error-triage-v2` | `37 * * * *` | no | superseded by `splunk-error-digest` |
| `anomaly-hunt-v2` | `41 6,18 * * *` | no | retired, no replacement |
| `homelab-ai-fabric-status-v2` | `3 */6 * * *` | no | replaced by the card of the same name |
| `splunk-hourly-digest-v3` | `52 * * * *` | no | superseded by `splunk-status-digest` |

`zammad-review` is disabled; its declaration remains in the direct-cron table
so a converge removes any installed copy, or pauses it where direct-cron
reconcile is skipped. `github-triage` remains paused under the throttle.

## Private assistant jobs

The `hermes-private` identity runs four catalog-backed assistant jobs in its
own cron store: `assistant-pulse` and `assistant-task-triage` hourly, then
`private-inbox-groom` and `private-evening-wrap` daily at
10:11 and 23:11 UTC. The daily jobs reuse the existing assistant catalog prompts;
all four use the local `medium` model route. Successful output and failure
notices both use `local`, so the identity keeps its results in its own store
without posting to a Slack channel. Its direct-cron reconcile gate allows these
local jobs even when Slack is not configured.

## Systemd units (not crons)

`hermes-gateway.service`, `hermes-dashboard.service`,
`hermes-brain-watchdog.timer` (+ its alert service), the optional
`hermes-brain-sync.timer`, and the optional `hermes-vikunja-bridge.service`
(off by default — see the role README).

Drift recovery: when the brain model changes, only *drifted* seeded jobs are
removed and re-seeded (`tasks/main.yml`); the canonical set is
`hermes_agent_seeded_cron_names`.

> **Cron names must not be substrings of one another.** The reconcile's
> existence test is a substring match against `cron list --all` — which is why
> the script digest is `splunk-error-digest` and not `splunk-error-triage`.
