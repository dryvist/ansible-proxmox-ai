# Recurring work is all plain cron now — Kanban is ad-hoc/follow-up only

Maintenance runs daily 06:00-07:00 UTC (long jobs use 04:00-10:00 UTC).
The script-fed Splunk digests run once daily after 07:00 UTC and post only new
findings. Every job has a named reader; a job without one is removed.

To withdraw a job, delete its row from the job table: the next converge removes the
installed job and names it. The role recognises its own jobs by the marker file it
writes for each one, so a job made by hand on the guest stays.

Every recurring workload — the Splunk fleet above, `github-triage`, the nightly wiki
pass, the 8h `review`, and (as of this reframe) `docs-sync` — is a
**direct-deliver cron job** (`hermes_agent_direct_cron_jobs`,
`tasks/reconcile_direct_cron.yml`), not a Kanban card and not an agentic cron
session. Each fires an isolated LLM run on its own schedule and delivers
straight to Slack (`--deliver`) — no board involved, `hermes_agent_kanban_cards`
no longer exists at all. This replaced an earlier Kanban-card design (#83): a
script-only enqueuer cron created one card per slot for the board's dispatcher
to run in a fresh worker session, which fixed #83's original state-leak
problem (INC-17120) but introduced its own silent-failure hazard — the worker
had to run `hermes kanban archive` as its own last action to free its
idempotency key for the next fire, and a skipped archive (model forgets, a
runtime cap killing the process, any flake) left the job silently dark
forever, since `hermes kanban complete` transitions to `done`, never
`archived`, and no atomic native alternative exists. A per-run (not stable)
idempotency key would have solved that deterministically, but it didn't need
solving: kanban is not for repetitive scheduled work by definition, docs-sync
included — it runs weekly on a fixed schedule. The board keeps doing what it
is actually for: ad-hoc work, and the follow-up cards these cron jobs
themselves file via `kanban_create` (`review`'s gap follow-ups,
`anomaly-hunt`'s findings, `ai-news`'s actionable items).

**Paused (wall clock).** `hermes-nightly-wiki`,
`splunk-triage`, `splunk-security`, `anomaly-hunt`, `review`, `backlog-sweep`
and `repo-scorecard` each exceed the 1800s wall clock — `enabled: false` in
`hermes_agent_direct_cron_jobs` plus a `cron pause` task
(`tasks/cron_reconcile.yml`) disable them without deleting the definitions.

`zammad-review` runs in the `homelab-admin` profile with the
`dryvist/zammad-incidents` skill. It is enabled only when the Zammad URL and
token, the primary gateway's Slack credentials, and the profile's routed
channel are configured. Its ticket notes are its output; it posts nothing.

**Real semantics `hermes cron create` cannot express natively** (verified
against the live CLI's `--help` and, for profile, against `cron/scheduler.py`
itself — not assumed):

- **`assignee`/profile selection** — no `cron create` flag exists. Restored
  via a per-job `hermes_home:` override (`zammad-review` → `homelab-admin`;
  `splunk-triage`, `splunk-security`, `splunk-admin-own-errors`,
  `splunk-deepdive`, `anomaly-hunt` → `splunk-admin`). The persistent gateway
  (`hermes-gateway.service`) ticks
  every profile home in-process and delivers a named profile's Slack output
  through the primary's `gateway.profile_routes` entry for that profile. The
  role no longer installs a per-profile `hermes cron tick` crontab: it had no
  adapters and dropped every report.
- **`max_runtime`** — no `cron create` flag either. The role adds an internal
  monotonic wall clock around every agentic cron conversation, independent of
  upstream's reset-on-activity `HERMES_CRON_TIMEOUT`. Script-only jobs retain
  their separate native script timeout.
- **`max_retries`** — no `cron create` equivalent. Not restored; an accepted,
  documented loss.
- **Outcome-based delivery split** (`channel_when_healthy`) — `--deliver` takes
  exactly one fixed target. Routine direct-cron jobs now use silent-by-default
  delivery instead of `channel_when_healthy`; the guard plumbing remains active
  for any job that still sets `channel_when_healthy`.
- **An identity's main channel is refused as a target.** While an identity's
  `hermes_agent_refuse_main_channel_targets` is on (the default for every identity
  except `hermes`), every entry of its jobs' deliver, failure and healthy-footer
  values must be empty, `local`, `log`, or `slack:<ID>` with an upper-case ID other
  than its home channel — with one exception: the twice-daily home-channel
  digest (`home_channel_digest: true`) is allowed to deliver to
  `slack:<home_channel>` (failure and footer targets remain checked). An
  installed job with a refused delivery or failure target
  is edited by id to local delivery and failure, then read back. If the read-back is
  not exactly `local` on both, each target is edited separately and read back again.
  If that still does not prove it, the job is withdrawn and read back. An installed
  job whose healthy footer names the main channel in any form, or names a channel that
  cannot be shown to be another one, has the whole job withdrawn and read back, because
  the footer is prompt text that an edit does not change. A job is never paused: the brain watchdog
  resumes paused seeded jobs. The converge fails and names the job when no read-back
  proves it stopped posting, and an unreadable job store fails it too. Every refused
  target fails the converge until it is corrected.

None of these were silently dropped.

**Direct-cron jobs stay silent by default**, and every one carries the
anti-fabrication evidence contract — both live in the pinned prompt catalog
(`hermes-direct-cron-contract.md` plus `hermes-direct-cron-delivery-silent.md`
by default, or `hermes-direct-cron-delivery-report.md` when a keep-list job
sets `report_every_run: true`, appended to every job's prompt with
`append_generic_footer | default(true)` in `reconcile_direct_cron_plan.yml`),
the same distinction that made the original enqueuer-footer design acceptable:
data, not a script.

## Twice-daily home-channel digest (`hermes_agent_direct_cron_jobs_digest`)

Every Hermes agent (except Donna, whose `assistant-daily-brief` and
`assistant-evening-wrap` serve as her digests) runs `daily-digest-morning` and
`daily-digest-evening` at `hermes_agent_digest_hours` (`[7, 17]`) and a
host-staggered odd minute from `hermes_agent_digest_minutes`. Each uses
`hermes-daily-digest.md` (`append_generic_footer: false`), appends `Window:
morning` or `Window: evening` plus `hermes_agent_digest_sections_group`,
`hermes_agent_digest_sections_agent` and the `digest_sections` of the agent's
capability table in `prompt_tail`, and delivers to
`slack:{{ hermes_agent_slack_home_channel }}` (`home_channel_digest: true`,
the sole scheduled exemption to the main-channel rule).

| Variable | Default | Meaning |
| --- | --- | --- |
| `hermes_agent_direct_cron_jobs` | — | the plain-cron job table (name, schedule, prompt var, skill, deliver target) — every recurring workload |
| `hermes_agent_slack_hermes_all_channel` | home channel id | default delivery channel for the agent's work reports |
| `hermes_agent_slack_splunk_channel` | work channel | destination for new Splunk findings |
| `hermes_agent_cron_failure_deliver` | local when unset | native destination for failed cron runs |
| `hermes_agent_superseded_kanban_enqueuer_cron_names` | — | the retired per-card `<job>-enqueue` crons + the old safety net, removed at converge |

## Master board digest (`kanban-digest`)

One report covering **everything the board did since this digest last ran** —
cards completed (with the worker's own summary, not just a title), cards that
failed, retried or **exited open** (the run ended and the card never reached a
settled column), and cards still running past their own `max_runtime`. It is the
report that makes per-workload digest crons redundant.

`--no-agent --script`, same contract as the script-fed Splunk digests: the script
reads `kanban.db` **read-only** (`mode=ro`) and its stdout is delivered verbatim.
No LLM and no network in the fact path, which is the point — this is the surface
that announces a wedged board, and a wedged board is usually a wedged brain. For
the same reason it is deliberately **absent from
`hermes_agent_seeded_cron_names`** so brain-fleet reconciliation cannot pause
the digest that reports a wedged board.

`hermes kanban` has no "every run that ended since T" query — `list --json`
carries task rows whose `result` column is null, and per-attempt outcome and
summary live in `runs --json <task_id>`, one task id at a time. One read-only SQL
query over `task_runs` replaces a per-card subprocess fan-out.

"Since the previous run" is a schema-versioned state file beside the Splunk
digests' state. Missing or corrupt degrades to one scheduling interval and
**says so** in the post; a broken read is delivered as an explicit `FAILED` line,
never as silence (an empty post would read as a healthy board).

**Quiet runs stay silent.** A run with no completion, failure, retry, overrun,
or degraded read to report returns `[SILENT]`; it never sends a periodic
heartbeat. Real activity and degraded reads remain visible on the work surface.

| Variable | Default | Meaning |
| --- | --- | --- |
| `hermes_agent_kanban_digest_interval_minutes` | `15` | the only place the cadence is written; schedule and fallback derive from it. Steady state hourly |
| `hermes_agent_kanban_digest_heartbeat_hours` | `0` | quiet-post ceiling; zero disables heartbeat posts |
| `hermes_agent_kanban_digest_cron_schedule` | derived | never set by hand |
| `hermes_agent_kanban_digest_channel` | `hermes_agent_digest_slack_channel` | delivery surface; never a literal id |
| `hermes_agent_kanban_digest_enabled` | derived | Slack bot + app tokens + channel set. No Splunk or brain dependency |

## Script-fed Splunk triage digests (`hermes_agent_triage_jobs`)

One template (`templates/splunk-triage.py.j2`) rendered once per job; adding a
job is config, not code. Both jobs report **error signatures**, not host volume.

Before (what the operator actually saw): a leaderboard of counters —
`openbao-02 / syslog — 18.0k events (was 17.9k)`. After: the fault leads, the
blast radius follows —

```text
:rotating_light: *NEW* `bao[<pid>]: <ts> [ERROR] storage.raft: failed to heartbeat to: peer=<ip>:<n> ... no route to host`
    3.5k events in the 1h window, absent from the previous run · openbao-02
`systemd[<pid>]: Failed to mount tmp.mount - Temporary Directory /tmp.`
    78 events (was 78) · 9 hosts: openbao-02, openbao-01, openbao-21 (+6 more)
```

Signatures are produced in Splunk by an ordered `rex mode=sed` chain that
normalises timestamps, pids, IPs, hex ids and finally bare digits. **The order
is load-bearing**: put the catch-all digit rule before the timestamp rule and an
ISO timestamp becomes `<n>-<n>-<n>T<n>:<n>:<n>`, splitting one fault across as
many signatures as it has distinct timestamps. A test pins the ordering.

Under-normalising is the safe direction and over-normalising is not: an
unrecognised varying token splits one fault into several signatures (visible and
fixable), while an over-broad rule merges genuinely different faults into one
(invisible, and it hides the thing you needed).

> **The MCP drops `earliest`.** Proven live 2026-07-28: `splunk_run_query`
> returns byte-identical results for `earliest=-1h`, `-24h` and `-7d`. Every
> hourly digest ever posted was a ~24h figure under a "last 1h" heading — which
> is how one host read as 18k errors/hour when its real hourly rate was 36, and
> was not even the estate's top error source. The window is therefore written
> **inline in the SPL**; the argument is still passed so the job stays correct
> if the server is ever fixed. `splunk-status-digest` passes `-24h`, which
> happens to match the server's default, so it is accidentally rather than
> deliberately correct — fix it there too when the MCP is touched.

Prompt bodies resolve from the floating `v1` catalog. `hermes_agent_catalog_prompt_sources`
maps prompt variables to `prompt_file` or ordered `prompt_files` references. Shared
fragments precede their consumers. Optional `template_vars` maps catalog template
inputs to role variables. Template lookups expand those inputs and strip each file's
frontmatter; parts join without separators or trimming. Direct cron job entries also
accept `prompt_files`. Explicit prompt-variable overrides take precedence.

## Model lane for agentic crons

Model selection is native per job: `hermes cron create --model` stores a pin,
and the scheduler resolves each fire as per-job pin > `cron.model` fleet
default > the main model. Direct-cron entries expose it as an optional
per-entry `model` key; an entry without one uses `hermes_agent_cron_model`.

The `small` lane cannot carry agentic crons on the pinned Hermes version:
agent init refuses any model whose advertised context window is below the
hardcoded 64,000-token minimum (`agent/model_metadata.py`
`MINIMUM_CONTEXT_LENGTH`, enforced by `agent/agent_init.py`
`_enforce_minimum_context`), and every `small`-lane profile advertises at
most 32,768. The cron fleet was set to `small` once (#2314) and reverted to
`medium` (#2335) after the refusal; the floor is not configurable and the
per-job pin carries no window override. Script-only (`--no-agent`) crons
take no model and are unaffected by the floor.
