"""Keep GPU profiles aligned with the router's projected route groups."""

import yaml

from _gpu_registry_small_alternatives import SMALL_CANDIDATES
from test_gpu_model_info_profile import _projected_entries
from test_gpu_registry import (
    ARTIFACT_FILES,
    REPO_ROOT,
    REGISTRY_DEFAULTS,
    REGISTRY_TASKS,
    _entries,
)


def test_router_consumes_the_shared_gpu_profile_projection() -> None:
    defaults = yaml.safe_load(REGISTRY_DEFAULTS.read_text(encoding="utf-8"))
    tasks = yaml.safe_load(REGISTRY_TASKS.read_text(encoding="utf-8"))
    projection = next(
        task["ansible.builtin.set_fact"]
        for task in tasks
        if task.get("name") == "Resolve GPU router upstream ids from artifact references"
    )

    assert "llm_router_gpu_profile_registry" in projection
    assert "llm_router_registry_gpu_profiles" in projection["llm_router_gpu_profile_registry"]
    assert "llm_router_gpu_profile_registry" in defaults["llm_router_model_registry"]

    entries = _entries()
    aliases_by_profile = {
        entry["profile"]: entry.get("stable_aliases", []) for entry in entries
    }
    qwen4_profile = "qwen4-35b-a3b-fp8-vllm-container"
    assert aliases_by_profile[qwen4_profile] == []
    assert all(not aliases for aliases in aliases_by_profile.values())

    studio_entries = yaml.safe_load(
        (REPO_ROOT / "llm-models.d/10-large.yml").read_text(encoding="utf-8")
    )["_llm_registry_large"]
    studio_primary = next(
        entry for entry in studio_entries if entry.get("serving_role") == "primary"
    )
    studio_aliases = [
        "subagent",
        "review-oss",
        "review-private",
        "review-local",
        "hermes-default",
        "default",
        "auto",
        "coding",
        "gate-review",
        "standard",
        "security-review",
        "critical",
        "long",
        "best",
    ]
    assert studio_primary["route_group"] == "medium"
    assert studio_primary["stable_aliases"] == studio_aliases
    assert {entry["profile"]: entry.get("route_group") for entry in entries} == {
        "small": "small",
        "small-c4-64k": "small",
        "small-k2-horizon": "small-trial-gpu",
        **{profile_name: "small" for profile_name in SMALL_CANDIDATES},
        qwen4_profile: "medium",
        **{entry["profile"]: None for entry in entries
           if entry["profile"] not in ({"small", "small-c4-64k",
                                        qwen4_profile, "small-k2-horizon"}
                                      | set(SMALL_CANDIDATES))},
    }

    qwen4_entry = next(
        entry for entry in entries if entry["profile"] == qwen4_profile
    )
    assert qwen4_entry["enabled"] is True
    assert qwen4_entry["servable"] is True
    assert qwen4_entry["route_group"] == "medium"

    medium_source_entries = [entry for entry in entries if entry.get("route_group") == "medium"]
    medium_projected_entries = [
        entry
        for entry in _projected_entries()
        if entry.get("tier") == "gpu" and entry.get("route_group") == "medium"
    ]
    artifacts = [
        artifact
        for path in ARTIFACT_FILES
        for key, values in yaml.safe_load(path.read_text(encoding="utf-8")).items()
        if key.startswith("_llm_model_artifacts") or key.endswith("_artifacts")
        for artifact in values
    ]
    artifacts_by_id = {artifact["artifact_id"]: artifact for artifact in artifacts}
    assert len(medium_source_entries) == 1
    assert len(medium_projected_entries) == 1
    medium_source = medium_source_entries[0]
    medium_projected = medium_projected_entries[0]
    expected_served_ids = [
        medium_source["client_model_id"],
        artifacts_by_id[medium_source["artifact_id"]]["hf_repo"],
        *[
            artifacts_by_id[artifact_id]["hf_repo"]
            for artifact_id in medium_source.get("additional_served_model_artifact_ids", [])
        ],
    ]
    assert medium_projected["served_model_ids"] == expected_served_ids
    assert len(expected_served_ids) == 3
    assert len(set(medium_projected["served_model_ids"])) == 3
