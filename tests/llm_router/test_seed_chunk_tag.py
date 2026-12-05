from __future__ import annotations

from pathlib import Path

import yaml


SERVING_PLAYBOOK = Path(__file__).resolve().parents[2] / "playbooks/llm-serving.yml"
SEED_PLAYS = {
    "Seed llm_router virtual keys, budgets, and caller-facing roles",
    "Fail loudly if the whole llm_router pool failed the reachability gate",
    "Ship the router pool's journal to the dedicated LLM Splunk index",
}


def _router_plays() -> list[dict]:
    plays = yaml.safe_load(SERVING_PLAYBOOK.read_text(encoding="utf-8"))
    return [play for play in plays if "llm_router" in play.get("tags", [])]


def test_seed_side_plays_form_their_own_chunk() -> None:
    tagged = {play["name"] for play in _router_plays() if "llm_router_seed" in play["tags"]}
    assert tagged == SEED_PLAYS


def test_seed_chunk_and_rolling_chunk_do_not_overlap() -> None:
    assert not [
        play["name"]
        for play in _router_plays()
        if {"llm_router_seed", "llm_router_rolling"} <= set(play["tags"])
    ]
