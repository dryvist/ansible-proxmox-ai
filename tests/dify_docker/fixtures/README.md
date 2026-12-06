# Dify agent DSL catalog fixtures

`agent-dsl-manifest.json` records the latest manifest snapshot available in
this checkout for local schema tests. The role fetches the current manifest
from the floating `v1` tag, then verifies every listed DSL against its SHA-256
entry from that same manifest before importing any public app.
