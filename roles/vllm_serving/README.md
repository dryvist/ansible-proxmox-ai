# vllm_serving

Serves only the `vllm` engine in its own GPU guest.

The shared `nvidia_gpu_guest` role owns NVIDIA userspace, CUDA, uv, and model-cache setup.
This role owns engine installation, profiles, systemd units, health checks, and profile switching within its engine.

This role honors `llm_gpu_serving_paused`; its stress-window sequence is
documented in the [GPU serving role README](../llm_gpu_serving/README.md#stress-window).

The role's general vLLM configuration is the `flash-next-64k-8-fp8-mtp` profile
that the shared engine map selects. Model-specific
runtime settings come from the selected profile and the artifact registry;
unavailable benchmark profiles remain disabled in `defaults/main/10-profiles.yml`.
Optional batching and chunked-prefill arguments are rendered only when a profile
sets them.
