# Cron output-validity guard

Successful JSON envelopes deliver only a non-empty string `outcome` as plain
text. Successful envelopes without a non-empty outcome are silent. Error
envelopes and other JSON values route one short issues-channel warning without
the JSON payload. An error dictionary uses its `message`, falling back to
`code`.

- Upstream file: `cron/scheduler.py`
- Decision: KEEP
- Reason: upstream has no minimum-length or truncation heuristic on successful cron deliveries at either release
- Evidence: [scheduler.py](https://github.com/NousResearch/hermes-agent/blob/v0.23.0/cron/scheduler.py)
