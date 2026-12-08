"""Temporary diagnostic: a test still running after 150 seconds ends its xdist worker,
so the controller reports the test by name."""
import os
import threading

_TIMERS = {}


def pytest_runtest_logstart(nodeid, location):
    if os.environ.get('PYTEST_XDIST_WORKER'):
        timer = threading.Timer(150, os._exit, args=(3,))
        timer.daemon = True
        timer.start()
        _TIMERS[nodeid] = timer


def pytest_runtest_logfinish(nodeid, location):
    timer = _TIMERS.pop(nodeid, None)
    if timer:
        timer.cancel()
