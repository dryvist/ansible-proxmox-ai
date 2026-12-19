import shutil
import subprocess
import tempfile
from pathlib import Path

import yaml
from test_a2a_config import ROLE_ROOT


def test_a2a_pingpong_turns_above_patched_cap_fails_role_assert() -> None:
    assert shutil.which("ansible-playbook"), "run this test inside the repository dev shell"
    task_path = ROLE_ROOT / "tasks" / "assert_a2a.yml"
    playbook = [{
        "name": "A2A pingpong turns cap negative case",
        "hosts": "localhost",
        "gather_facts": False,
        "connection": "local",
        "vars": {
            "hermes_agent_a2a_inbound_enabled": True,
            "hermes_agent_a2a_inbound_token": "fixture-inbound-token",
            "hermes_agent_a2a_max_pingpong_turns": 51,
            "hermes_agent_a2a_authorized_peers": [],
            "hermes_agent_env_prefix": "HERMES",
            "hermes_agent_id": "hermes",
        },
        "tasks": [{
            "name": "Run the role's A2A assertion tasks",
            "ansible.builtin.import_tasks": str(task_path),
        }],
    }]

    with tempfile.TemporaryDirectory(prefix="hermes-a2a-pingpong-test-") as temp_dir:
        path = Path(temp_dir) / "negative.yml"
        path.write_text(yaml.safe_dump(playbook, sort_keys=False))
        result = subprocess.run(
            ["ansible-playbook", "--inventory", "localhost,", str(path)],
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )

    output = result.stdout + result.stderr
    assert result.returncode != 0
    assert "hermes_agent_a2a_max_pingpong_turns must be between 1 and 50" in output


def test_a2a_pingpong_cap_patch_raises_hard_limit() -> None:
    assert shutil.which("ansible-playbook"), "run this test inside the repository dev shell"
    task_path = ROLE_ROOT / "tasks" / "patches_a2a_pingpong_cap.yml"
    upstream = (
        "_DEFAULT_MAX_PINGPONG, _HARD_MAX_PINGPONG = 5, 20\n\n\n"
        "def max_pingpong_turns() -> int:\n"
        '    v = _env_int("A2A_MAX_PINGPONG_TURNS", _DEFAULT_MAX_PINGPONG)\n'
        "    return max(1, min(v, _HARD_MAX_PINGPONG))\n"
    )
    with tempfile.TemporaryDirectory(prefix="hermes-a2a-patch-test-") as temp_dir:
        tmp = Path(temp_dir)
        proto_path = tmp / "plugins" / "platforms" / "a2a" / "protocol.py"
        proto_path.parent.mkdir(parents=True)
        proto_path.write_text(upstream)
        playbook_path = tmp / "patch.yml"
        playbook_path.write_text(yaml.safe_dump([{
            "name": "Apply and re-verify A2A pingpong cap patch",
            "hosts": "localhost",
            "gather_facts": False,
            "connection": "local",
            "vars": {"hermes_agent_install_dir": str(tmp)},
            "handlers": [{
                "name": "Restart hermes-gateway",
                "ansible.builtin.debug": {"msg": "restarted"},
            }],
            "tasks": [{
                "name": "Run the A2A ping-pong cap patch tasks",
                "ansible.builtin.import_tasks": str(task_path),
            }],
        }], sort_keys=False))

        for run in range(2):
            result = subprocess.run(
                ["ansible-playbook", "--inventory", "localhost,", str(playbook_path)],
                capture_output=True,
                text=True,
                check=False,
                timeout=30,
            )
            assert result.returncode == 0, result.stdout + result.stderr
            if run == 1:
                assert "changed=0" in result.stdout

        assert "_DEFAULT_MAX_PINGPONG, _HARD_MAX_PINGPONG = 5, 50" in proto_path.read_text()
