"""Closing a tracker task sends only the done flag, as a merge patch."""

import json
import urllib.error
from pathlib import Path
from types import ModuleType
from unittest.mock import MagicMock, patch

import pytest

SCRIPT = Path(__file__).parents[2] / "roles/agent_guest/templates/agent-task.py.j2"


def _load():
    module = ModuleType("task_script_under_test")
    exec(compile(SCRIPT.read_text(), str(SCRIPT), "exec"), module.__dict__)
    module.VIKUNJA_URL = "https://vikunja.example.invalid"
    return module


def test_close_is_a_merge_patch():
    module = _load()
    with patch.object(module.urllib.request, "urlopen", MagicMock()) as urlopen:
        urlopen.return_value.__enter__.return_value.read.return_value = b""
        module.mark_done(7)
    request = urlopen.call_args.args[0]
    assert request.get_method() == "PATCH"
    assert request.full_url == "https://vikunja.example.invalid/api/v2/tasks/7"
    assert json.loads(request.data) == {"done": True}


def test_only_not_modified_counts_as_closed():
    module = _load()
    for code in (304, 500):
        error = urllib.error.HTTPError("https://vikunja.example.invalid", code, "", {}, None)
        with patch.object(module.urllib.request, "urlopen", side_effect=error):
            if code == 304:
                module.mark_done(7)
            else:
                with pytest.raises(urllib.error.HTTPError):
                    module.mark_done(7)
