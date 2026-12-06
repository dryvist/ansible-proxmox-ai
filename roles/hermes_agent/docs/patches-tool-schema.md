# Tool-schema source patches

## `patches_freeform_object.yml` — free-form object tool parameters stay fillable

- Upstream files: `tools/schema_sanitizer.py`, `tools/mcp_tool_schema.py`
- Decision: KEEP — temporary; remove once the pinned release carries the fix
- Reason: the pinned release adds an empty `properties: {}` to free-form object
  parameters, which schema-enforcing lanes read as "no fields" and answer with
  `{}`. The patch marks source objects that name no shape keyword
  `additionalProperties: true` in both schema stages
- Evidence: `hermes-agent pull request 153827` (open, unmerged)
