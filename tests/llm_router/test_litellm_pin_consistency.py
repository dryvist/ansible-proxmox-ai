"""The litellm[proxy] version lives only in its Renovate-managed pin
(defaults/main/00-identity.yml). Docs name the pin file, never a version
number, so a Renovate bump cannot leave them citing a release nobody runs.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml
from packaging.requirements import Requirement

REPO_ROOT = Path(__file__).resolve().parents[2]

PIN_FILE = REPO_ROOT / "roles" / "llm_router" / "files" / "requirements.in"
LOCK_FILE = REPO_ROOT / "roles" / "llm_router" / "files" / "requirements.txt"
IDENTITY_FILE = REPO_ROOT / "roles" / "llm_router" / "defaults" / "main" / "00-identity.yml"
INSTALL_TASK = REPO_ROOT / "roles" / "llm_router" / "tasks" / "install-runtime.yml"
RENOVATE_FILE = REPO_ROOT / "renovate.json"

# Docs that describe LiteLLM release behavior.
DOCS = [
    REPO_ROOT / "roles" / "llm_router" / "README.md",
    REPO_ROOT / "docs" / "LLM_ROUTER_SETTINGS_SEED_MODE.md",
]

VERSION_RE = re.compile(r"\b\d+\.\d+\.(?:\d+|x)\b|\bv\d+[.-]\d+[.-]\d+\b")


def test_pin_is_declared():
    source = PIN_FILE.read_text()
    pin = re.search(r"(?m)^litellm\[proxy\]==(?P<version>\d+\.\d+\.\d+)$", source)
    assert pin, f"{PIN_FILE} does not declare a litellm[proxy]==X.Y.Z pin"
    assert "# renovate: datasource=pypi depName=litellm" in source
    assert "requirements.in" in IDENTITY_FILE.read_text()

    lock_pin = re.search(
        r"(?m)^litellm(?:\[proxy\])?==(?P<version>\d+\.\d+\.\d+)",
        LOCK_FILE.read_text(),
    )
    assert lock_pin and lock_pin.group("version") == pin.group("version"), (
        "The compiled lock must contain the Renovate-managed LiteLLM source pin"
    )


def test_every_compiled_requirement_has_a_hash():
    lock = LOCK_FILE.read_text()
    package_line = re.compile(r"^[A-Za-z0-9_.-]+(?:\[[^]\n]+\])?==")
    lines = lock.splitlines()
    blocks = []
    for index, line in enumerate(lines):
        if not package_line.match(line):
            continue
        block = [line]
        for following in lines[index + 1 :]:
            if package_line.match(following):
                break
            block.append(following)
        blocks.append((line, "\n".join(block)))

    assert blocks, f"{LOCK_FILE} has no compiled package entries"
    unhashed = [line for line, block in blocks if "--hash=sha256:" not in block]
    assert not unhashed, "Compiled requirements without hashes:\n" + "\n".join(unhashed)


def test_installer_uses_hash_enforcement():
    task = INSTALL_TASK.read_text()
    assert 'requirements: "{{ llm_router_home }}/requirements.txt"' in task
    assert "extra_args: --require-hashes" in task


def test_default_pip_requirements_are_named_exact_pins():
    defaults_dir = IDENTITY_FILE.parent
    requirements = []
    for path in defaults_dir.glob("*.yml"):
        for name, value in yaml.safe_load(path.read_text()).items():
            if name.endswith(("_pip_packages", "_uv_package")) and "{{" not in str(value):
                requirements.extend(value if isinstance(value, list) else [value])
    assert requirements
    for value in requirements:
        requirement = Requirement(value)
        assert len(requirement.specifier) == 1, value
        assert next(iter(requirement.specifier)).operator == "==", value


def test_uv_pin_uses_renovate_requirement_list_annotation():
    source = IDENTITY_FILE.read_text()
    assert re.search(
        r'(?m)^llm_router_uv_package:\n'
        r'  # renovate: datasource=pypi depName=uv\n'
        r'  - "uv==(?P<version>\d+\.\d+\.\d+)"$',
        source,
    ), "Use the shared Renovate requirement-list matcher to preserve the package name"


def test_renovate_compiles_the_lock_with_the_pypi_source():
    config = json.loads(RENOVATE_FILE.read_text())
    lock_pattern = "/^roles\\/llm_router\\/files\\/requirements\\.txt$/"
    assert lock_pattern in config["pip-compile"]["managerFilePatterns"]
    assert any(
        rule.get("matchManagers") == ["pip_requirements"]
        and rule.get("matchFileNames") == ["roles/llm_router/files/requirements.txt"]
        and rule.get("enabled") is False
        for rule in config["packageRules"]
    ), "The generated lock must be handled only by the pip-compile manager"


RELEASE_AGE_UNIT_DAYS = {"hour": 1 / 24, "day": 1, "week": 7}


def test_litellm_rule_holds_updates_for_at_least_seven_days():
    config = json.loads(RENOVATE_FILE.read_text())
    rules = [
        rule
        for rule in config["packageRules"]
        if "litellm" in (
            *rule.get("matchDepNames", []),
            *rule.get("matchPackageNames", []),
        )
    ]
    assert len(rules) == 1, (
        f"Expected exactly one package rule matching litellm, found {len(rules)}"
    )
    minimum_release_age = rules[0].get("minimumReleaseAge")
    assert minimum_release_age, "The litellm package rule must set minimumReleaseAge"
    match = re.fullmatch(
        r"(?P<quantity>\d+)\s*(?P<unit>hour|day|week)s?",
        str(minimum_release_age),
    )
    assert match, (
        f"minimumReleaseAge {minimum_release_age!r} is not a <number> <unit> duration"
    )
    age_days = int(match.group("quantity")) * RELEASE_AGE_UNIT_DAYS[match.group("unit")]
    assert age_days >= 7, (
        f"minimumReleaseAge {minimum_release_age!r} is shorter than the 7-day cooldown"
    )


def test_prisma_stays_on_the_client_litellm_reconnects_with():
    """LiteLLM's reconnect writes the 0.11.x client's _Prisma__engine slot; the
    reason is on the pin in requirements.in. The source pin, the lock and the
    Renovate hold must all stay below 0.12, or reconnects fail again."""
    from packaging.version import Version

    source_pin = re.search(r"(?m)^prisma==(?P<version>\S+)$", PIN_FILE.read_text())
    lock_pin = re.search(r"(?m)^prisma==(?P<version>\S+) ", LOCK_FILE.read_text())
    assert source_pin and lock_pin, "prisma must be pinned in requirements.in and the lock"
    assert source_pin.group("version") == lock_pin.group("version")
    assert Version(source_pin.group("version")) < Version("0.12.0")

    config = json.loads(RENOVATE_FILE.read_text())
    holds = [
        rule.get("allowedVersions")
        for rule in config["packageRules"]
        if "prisma" in rule.get("matchPackageNames", [])
    ]
    assert holds == ["<0.12.0"], f"Expected one Renovate hold of prisma <0.12.0, found {holds}"

def test_docs_cite_no_version_number():
    offenders = [
        f"{path.relative_to(REPO_ROOT)}:{number}: {line.strip()}"
        for path in DOCS
        for number, line in enumerate(path.read_text().splitlines(), 1)
        if VERSION_RE.search(line)
    ]
    assert not offenders, (
        "Version numbers belong in Renovate-managed pins; name the pin file instead:\n"
        + "\n".join(offenders)
    )
