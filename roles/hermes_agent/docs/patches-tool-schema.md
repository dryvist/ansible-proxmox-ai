# Tool-schema source patches

## `patches_freeform_object.yml` — free-form object tool parameters stay fillable

- Upstream files: `tools/schema_sanitizer.py`, `tools/mcp/schema.py`
- Decision: KEEP — temporary; remove once the pinned release carries the fix
- Reason: the pinned release adds an empty `properties: {}` to free-form object
  parameters, which schema-enforcing lanes read as "no fields" and answer with
  `{}`. The patch marks source objects that name no shape keyword
  `additionalProperties: true` in both schema stages
- Evidence: `hermes-agent pull request 153827` (open, unmerged)

## `patches_mcp_cache_hint.yml` — lazy tool servers start from their cached list

- Upstream file: `tools/mcp/client.py`
- Decision: KEEP — temporary; remove once the pinned release carries the fix
- Reason: the MCP library fills in a cache lifetime of 0 ms when a server sends
  none. Hermes then treats each cached tool list as expired, and `lazy: true`
  never applies. The patch counts only a lifetime the server sent
- Evidence: `hermes-agent pull request 165210` (open, unmerged)
