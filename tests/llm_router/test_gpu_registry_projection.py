"""Keep GPU profiles aligned with the router's projected route groups."""

import yaml

from _gpu_registry_small_alternatives import SMALL_CANDIDATES
from test_gpu_registry import REPO_ROOT, REGISTRY_DEFAULTS, REGISTRY_TASKS, _entries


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
    qwen4_profile = "qwen4-35b-a3b-ud-q6-k-xl"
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
