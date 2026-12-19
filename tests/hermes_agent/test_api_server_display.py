"""API replies carry only the final answer.

Hermes puts its api_server platform on the high display tier, which keeps
interim assistant messages on, so text the model writes between tool calls
reaches the API reply. The managed config pins that platform to final answers.

Runs bare (`python3 tests/hermes_agent/test_api_server_display.py`) or under pytest.
"""

from pathlib import Path

import yaml

DEFAULTS = (Path(__file__).resolve().parents[2]
            / "roles/hermes_agent/defaults/main/21-managed-config.yml")


def test_the_api_server_platform_sends_only_the_final_answer() -> None:
    config = yaml.safe_load(DEFAULTS.read_text())["hermes_agent_managed_config"]
    api = config["display"]["platforms"]["api_server"]
    assert api["interim_assistant_messages"] is False
    assert api["tool_progress"] == "off"
    assert api["show_reasoning"] is False


if __name__ == "__main__":
    test_the_api_server_platform_sends_only_the_final_answer()
    print("ok  test_the_api_server_platform_sends_only_the_final_answer")
