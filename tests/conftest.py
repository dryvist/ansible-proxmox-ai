"""Temporary diagnostic: name the test each worker is running when the suite stalls."""
import os
import subprocess
import sys
import threading
from pathlib import Path

_STATE = Path(os.environ.get('RUNNER_TEMP', '/tmp')) / 'pytest-current'


def pytest_configure(config):
    if os.environ.get('PYTEST_XDIST_WORKER'):
        return
    _STATE.mkdir(parents=True, exist_ok=True)

    def dump():
        out = sys.__stderr__
        out.write('\n==== STALL DIAGNOSTIC ====\n')
        for f in sorted(_STATE.glob('*')):
            out.write(f'{f.name}: {f.read_text()}\n')
        out.write(subprocess.run(['ps', '-ef', '--forest'], capture_output=True, text=True).stdout)
        out.flush()

    timer = threading.Timer(780, dump)
    timer.daemon = True
    timer.start()


def pytest_runtest_logstart(nodeid, location):
    worker = os.environ.get('PYTEST_XDIST_WORKER', 'main')
    _STATE.mkdir(parents=True, exist_ok=True)
    (_STATE / worker).write_text(nodeid)
