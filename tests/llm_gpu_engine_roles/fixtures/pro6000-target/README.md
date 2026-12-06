# Sanitized GPU serving target output

Captured on 2026-10-07 with read-only commands in the live GPU guest. These
fixtures record the NVIDIA query, relative model-store listing, and rendered
active serving unit used by the host-contract test. The guest and node
identifiers, absolute model-cache mount root, listener address, serials, and
secret fields are omitted or replaced with variable placeholders.

The sources are `nvidia-smi --query-gpu=name,driver_version,memory.total
--format=csv`, a relative listing of the active model-store repositories and
files, and `systemctl cat llm-gpu-serving-qwen36-35b-a3b.service`. The captured
unit uses `LISTEN_ADDRESS` and `{{ llm_gpu_serving_model_cache_path }}` in
place of deployment-specific values. The captured unit's profile-specific
lines (`--max-model-len`, `--max-num-seqs`, the KV dtype, and the kernel
backends) track the repo's `qwen36-35b-a3b` profile — the registered vLLM
profile for the captured Qwen3.6 NVFP4 artifact — between live re-captures;
every other line stays as captured.
