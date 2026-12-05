"""The registered medium GPU profile admits the caller's capped context.

The artifact registry owns the model's native context window. A long-context
caller must have a serving medium GPU profile that admits the 200000-token
input-plus-output cap. Pre-call context checks are enabled so oversized
requests can be steered to the widest eligible medium deployment.
"""

from pathlib import Path

import yaml

from test_gpu_registry import _serving_profiles

REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTRY_DIR = REPO_ROOT / "llm-models.d"
ROUTER_CONFIG_TEMPLATE = REPO_ROOT / "roles/llm_router/templates/config.yaml.j2"
MEDIUM = "medium"
ENGINE_WINDOW_FIELD = "max_model_len"


def _slices():
    for path in sorted(REGISTRY_DIR.glob("*.yml")):
        for key, entries in yaml.safe_load(path.read_text(encoding="utf-8")).items():
            if key.startswith("_llm_model_artifacts") or key.endswith("_artifacts"):
                continue
            yield from (e for e in entries if isinstance(e, dict) and "client_model_id" in e)


def _artifacts_by_id():
    artifacts = {}
    for path in sorted(REGISTRY_DIR.glob("*artifacts*.yml")):
        for entries in yaml.safe_load(path.read_text(encoding="utf-8")).values():
            for artifact in entries:
                artifacts[artifact["artifact_id"]] = artifact
    return artifacts


def _medium_gpu_entries(profiles):
    return [
        entry
        for entry in _slices()
        if entry.get("route_group") == MEDIUM
        and entry.get("profile") in profiles
        and entry.get("artifact_id")
    ]


def test_medium_gpu_profile_admits_the_capped_maximum_context():
    profiles = _serving_profiles()
    entries = _medium_gpu_entries(profiles)
    assert entries, "the medium route has no registered GPU profile"
    artifacts = _artifacts_by_id()
    native_windows = {
        artifacts[entry["artifact_id"]]["context_window_tokens"] for entry in entries
    }
    assert len(native_windows) == 1, f"medium GPU artifacts disagree on native context: {native_windows}"
    capped = min(native_windows.pop(), 200000)
    eligible = [
        entry
        for entry in entries
        if profiles[entry["profile"]][ENGINE_WINDOW_FIELD] >= capped
    ]
    assert eligible, f"no medium GPU profile admits the {capped}-token cap"
    assert any(entry.get("enabled") is True and entry.get("servable") is True for entry in eligible)


def test_pre_call_checks_can_steer_oversize_prompts_to_that_leg():
    assert "enable_pre_call_checks: true" in ROUTER_CONFIG_TEMPLATE.read_text(encoding="utf-8")
    profiles = _serving_profiles()
    entries = _medium_gpu_entries(profiles)
    assert entries, "the medium route has no registered GPU profile"
    widest = max(profiles[entry["profile"]][ENGINE_WINDOW_FIELD] for entry in entries)
    assert any(
        entry.get("enabled") is True
        and entry.get("servable") is True
        and profiles[entry["profile"]][ENGINE_WINDOW_FIELD] == widest
        for entry in entries
    ), "no enabled medium GPU deployment is the widest profile"
