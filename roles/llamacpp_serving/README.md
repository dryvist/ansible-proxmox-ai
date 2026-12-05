# llamacpp_serving

Serves only the `llama_cpp` engine in its own GPU guest.

The shared `nvidia_gpu_guest` role owns NVIDIA userspace, CUDA, uv, and model-cache setup.
This role owns engine installation, profiles, systemd units, health checks, and profile switching within its engine.

llama.cpp release tag and CUDA asset names come from the shared
`llamacpp_release` contract and are installed only when the recorded asset
changes. Downloads use the published inventory's `cache_proxy_urls.apt_cache` list.

The role keeps the `small` and `max` profiles for llama.cpp guests. The shared
GPU profile registry supplies the selected model artifact; model bytes and
quantization remain defined in `llm-models.d/`.
This role honors `llm_gpu_serving_paused`; its stress-window sequence is
documented in the [GPU serving role README](../llm_gpu_serving/README.md#stress-window).
