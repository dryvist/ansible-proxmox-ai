"""Self-check for the wired-memory-ceiling trajectory watch script.

Renders the deployed splunk-wired-trajectory.py.j2 (same technique as
_splunk_triage_shared.py: substitute the Jinja config lines, exec as a module)
so this exercises the shipped artifact, not a hand-copied approximation.

Runs bare (`python3 tests/hermes_agent/test_wired_trajectory.py`) or under
pytest. Plain asserts, no fixtures, no framework.
"""

from _collection_paths import hermes_role_root
import re
import types
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATE_PATH = hermes_role_root("hermes_agent") / 'templates' / 'splunk-wired-trajectory.py.j2'

FIXTURE_CONFIG = {
    "ENV_PATH": "/tmp/unused.env",
    "TITLE": "Wired-memory trajectory [wired-trajectory]",
    "INDEX": "mac_perf",
    "SOURCETYPE": "macos-wired-memory",
    "EARLIEST": "-6h",
    "ISSUES_MARKER": "[ISSUES]",
    "STATE_PATH": "/tmp/wired-trajectory-selfcheck/state.json",
}
FIXTURE_RATIO = {"CRITICAL_RATIO": 0.90, "HORIZON_HOURS": 6}


def load_module():
    out = []
    for line in TEMPLATE_PATH.read_text().splitlines():
        if "ansible_managed" in line:
            continue
        match = re.match(r"^(\w+) = .*\{\{", line)
        if match:
            name = match.group(1)
            if name in FIXTURE_CONFIG:
                out.append(f"{name} = {FIXTURE_CONFIG[name]!r}")
            elif name in FIXTURE_RATIO:
                out.append(f"{name} = {FIXTURE_RATIO[name]!r}")
            else:
                raise AssertionError(f"template config {name} has no self-check fixture")
            continue
        out.append(line)
    rendered = "\n".join(out)
    assert "{{" not in rendered, "self-check left an unrendered Jinja expression"
    mod = types.ModuleType("splunk_wired_trajectory")
    exec(compile(rendered, str(TEMPLATE_PATH), "exec"), mod.__dict__)  # noqa: S102
    return mod


MOD = load_module()

HOUR = 3600


def samples(ratios, spacing=15 * 60, start=0):
    """[(epoch, ratio, wired_bytes, ceiling_bytes), ...] evenly spaced."""
    return [(start + i * spacing, r, r * 100e9, 100e9) for i, r in enumerate(ratios)]


def test_zero_rows_is_stated_not_silent():
    report, _ = MOD.build_report([])
    assert "Zero rows" in report
    assert "mac_perf" in report


def test_step_change_beats_slow_climb_when_both_present():
    # A rank load: one big jump (0.10 -> 0.30 within one 15-min sample,
    # implying 0.8 ratio/hr) then flat — must read as STEP, not CLIMB.
    s = samples([0.10, 0.10, 0.10, 0.30, 0.30, 0.30])
    report, _ = MOD.build_report(s)
    assert "STEP CHANGE" in report
    assert "SLOW CLIMB" not in report


def test_slow_sustained_climb_reads_as_leak_with_an_eta():
    # Steady 15-min-cadence climb: 0.10 -> 0.40 over 6h = 0.05/hr, each
    # sample-to-sample step only 0.0125 — nowhere near step-change territory.
    ratios = [0.10 + 0.0125 * i for i in range(25)]
    s = samples(ratios, spacing=15 * 60)
    report, _ = MOD.build_report(s)
    assert "SLOW CLIMB" in report
    assert "STEP CHANGE" not in report
    assert "leak" in report.lower()
    assert "h to the 0.90" in report


def test_flat_series_is_stable_not_climbing():
    s = samples([0.10] * 6, spacing=15 * 60)
    report, _ = MOD.build_report(s)
    assert "Stable" in report
    assert "STEP CHANGE" not in report and "SLOW CLIMB" not in report


def test_falling_series_reported_as_falling():
    ratios = [0.40 - 0.0125 * i for i in range(25)]
    s = samples(ratios, spacing=15 * 60)
    report, _ = MOD.build_report(s)
    assert "Falling" in report


# --- verdict gate (Vikunja 1859): post only a climb inside the horizon -------


def test_verdicts_are_named_for_every_shape():
    _, v = MOD.build_report([])
    assert v == "NO_DATA"
    _, v = MOD.build_report(samples([0.10, 0.10, 0.10, 0.30, 0.30, 0.30]))
    assert v == "STEP"
    # 0.10 -> 0.40 over 6h at 0.05/hr: 10h from 0.90, outside a 6h horizon.
    _, v = MOD.build_report(samples([0.10 + 0.0125 * i for i in range(25)]))
    assert v == "CLIMB_DISTANT"
    _, v = MOD.build_report(samples([0.30] * 6))
    assert v == "STABLE"
    _, v = MOD.build_report(samples([0.50 - 0.02 * i for i in range(6)]))
    assert v == "FALLING"


def test_a_climb_is_only_a_climb_inside_the_horizon():
    # 0.70 -> 0.85 over 6h = 0.025/hr: 2h from 0.90 -> inside a 6h horizon.
    _, near = MOD.build_report(samples([0.70 + 0.00625 * i for i in range(25)]))
    assert near == "CLIMB"
    # 0.10 -> 0.25 over 6h = 0.025/hr: 26h from 0.90 -> a trend, not a warning.
    _, far = MOD.build_report(samples([0.10 + 0.00625 * i for i in range(25)]))
    assert far == "CLIMB_DISTANT"


if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS: {name}")
            except AssertionError as e:
                failures += 1
                print(f"FAIL: {name}: {e}")
    print(f"\n{'All tests passed.' if not failures else f'{failures} failure(s).'}")
    raise SystemExit(1 if failures else 0)
