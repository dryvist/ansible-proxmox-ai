"""A tags-only launch that names no tags is refused before anything else runs."""

from pathlib import Path

import yaml

SITE = Path(__file__).resolve().parents[1] / "playbooks" / "site.yml"


def test_refusal_is_the_first_play_and_runs_only_on_tags_required():
    first = yaml.safe_load(SITE.read_text())[0]
    assert first["hosts"] == "localhost"
    assert first["tags"] == ["never", "tags_required"]
    assert "reject('eq', 'tags_required')" in first["tasks"][0]["ansible.builtin.assert"]["that"]
