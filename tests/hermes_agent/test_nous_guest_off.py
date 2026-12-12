"""Every config the role renders switches the Nous guest identity off."""

from __future__ import annotations

from test_profile_contract import ROLE_ROOT

TEMPLATES = ("config.yaml.j2", "config-profile.yaml.j2", "config-public-gateway.yaml.j2")


def test_every_config_template_turns_the_nous_guest_off() -> None:
    shared = (ROLE_ROOT / "templates" / "config-nous.yaml.j2").read_text()
    assert "\nnous:\n  guest: false\n" in shared
    for name in TEMPLATES:
        src = (ROLE_ROOT / "templates" / name).read_text()
        assert src.count("{% include 'config-nous.yaml.j2' +%}") == 1, name
        assert "nous:" not in src, name
