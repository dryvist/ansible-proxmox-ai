"""Pin the ClickHouse config.d override that the langfuse_docker role renders."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

import jinja2
import yaml

ROLE_DIR = Path(__file__).resolve().parents[2] / "roles/langfuse_docker"
DEFAULTS_DIR = ROLE_DIR / "defaults/main"
OVERRIDE_TEMPLATE = ROLE_DIR / "templates/clickhouse-system-logs.xml.j2"
COMPOSE_TEMPLATE = ROLE_DIR / "templates/docker-compose.yml.j2"
OVERRIDE_MOUNT = (
    "{{ langfuse_docker_clickhouse_config_dir }}/system_logs.xml"
    ":/etc/clickhouse-server/config.d/system_logs.xml:ro"
)


def _render_override() -> ET.Element:
    defaults: dict = {}
    for path in sorted(DEFAULTS_DIR.glob("*.yml")):
        defaults.update(yaml.safe_load(path.read_text(encoding="utf-8")))
    rendered = jinja2.Template(
        OVERRIDE_TEMPLATE.read_text(encoding="utf-8")
    ).render(**defaults)
    return ET.fromstring(rendered)


def test_logger_level_is_information():
    root = _render_override()

    assert root.findtext("logger/level") == "information"


def test_each_system_log_is_declared_once():
    # ClickHouse reads only the first of two same-named elements in one file.
    tags = [child.tag for child in _render_override()]

    assert len(tags) == len(set(tags)), tags


def test_kept_system_logs_expire_after_14_days():
    root = _render_override()

    for table in ("query_log", "part_log"):
        assert root.findtext(f"{table}/ttl") == (
            "event_date + INTERVAL 14 DAY DELETE"
        ), table


def test_other_system_logs_are_removed_without_redefining_the_tables():
    root = _render_override()

    for table in ("trace_log", "metric_log", "asynchronous_metric_log",
                  "processors_profile_log", "text_log", "opentelemetry_span_log"):
        log = root.find(table)
        assert log is not None and log.get("remove") == "1", table
        assert len(list(log)) == 0, table


def test_compose_mounts_the_override_into_config_d_read_only():
    assert OVERRIDE_MOUNT in COMPOSE_TEMPLATE.read_text(encoding="utf-8")
