# vllm_container_serving

Serves a model with the upstream vLLM container image (`docker.io/vllm/vllm-openai`
pinned by digest) as a Podman Quadlet systemd unit on a GPU guest.

## What it does

- Installs `podman` from the distribution repository.
- Configures the NVIDIA container toolkit apt repository with a keyring file and
  installs `nvidia-container-toolkit`.
- Generates `/etc/cdi/nvidia.yaml` via `nvidia-ctk cdi generate` on first run and
  via handler when the toolkit package updates.
- Asserts the local model directory exists and contains `config.json` (never
  downloads models on the guest).
- Stops and disables (never deletes) the previously active llama.cpp unit on the
  guest.
- Renders `/etc/containers/systemd/<unit>.container`, reloads systemd, enables
  and starts the generated service, publishes declared serving metrics, and
  waits up to 20 minutes for `GET /v1/models` to return HTTP 200.

## Profiles

- `qwen4-35b-a3b-fp8-vllm-container`: serves Qwen4 35B-A3B FP8 with
  automatic tool choice, prefix caching and sampled cache-residency metrics.
