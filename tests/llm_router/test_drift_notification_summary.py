"""Tests for the bounded router drift notification summary."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest


PLUGIN = Path(__file__).parents[2] / "roles/llm_router/filter_plugins/drift_notifications.py"
SPEC = spec_from_file_location("drift_notifications", PLUGIN.resolve())
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class DriftNotificationSummaryTests(unittest.TestCase):
    def test_empty_findings_return_empty_summary_and_empty_input_hash(self):
        result = MODULE.drift_notification_summary([])

        self.assertEqual(result["text"], "")
        self.assertEqual(result["total"], 0)
        self.assertEqual(result["counts"], {})
        self.assertEqual(result["items"], [])
        self.assertEqual(
            result["fingerprint"],
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )

    def test_46_findings_have_expected_counts_and_bounded_non_item_summary(self):
        alias_names = []
        findings = [
            {
                "git_file": "inventory/router-a.yml",
                "item": f"key alias metadata-{index:02d} flags metadata_tags",
            }
            for index in range(28)
        ]
        findings.extend(
            {
                "git_file": "inventory/router-b.yml",
                "item": f"key alias permission-{index:02d} flags object_permission",
            }
            for index in range(8)
        )
        findings.extend(
            {
                "git_file": "inventory/router-a.yml",
                "item": f"key alias settings-{index:02d} flags router_settings",
            }
            for index in range(8)
        )
        findings.extend(
            {
                "git_file": "inventory/router-b.yml",
                "item": f"untracked key alias untracked-{index:02d}",
            }
            for index in range(2)
        )
        alias_names.extend(f"metadata-{index:02d}" for index in range(28))
        alias_names.extend(f"permission-{index:02d}" for index in range(8))
        alias_names.extend(f"settings-{index:02d}" for index in range(8))
        alias_names.extend(f"untracked-{index:02d}" for index in range(2))

        result = MODULE.drift_notification_summary(
            findings, detail_ref="/var/lib/llm-router/drift-state.json"
        )
        self.assertEqual(result["total"], 46)
        self.assertEqual(
            result["counts"],
            {
                "metadata_tags": 28,
                "object_permission": 8,
                "router_settings": 8,
                "untracked": 2,
                "other": 0,
            },
        )
        lines = result["text"].splitlines()
        self.assertLessEqual(len(lines), 8)
        self.assertIn("total=46", lines[0])
        self.assertIn("inventory/router-a.yml, inventory/router-b.yml", lines[0])
        self.assertEqual(
            lines[-1], "Full list: /var/lib/llm-router/drift-state.json"
        )
        self.assertEqual(
            result["items"],
            [
                f"{finding['git_file']}: {finding['item']}"
                for finding in sorted(
                    { (finding["git_file"], finding["item"]) for finding in findings }
                )
            ],
        )
        for alias in alias_names:
            self.assertNotIn(alias, result["text"])

    def test_fingerprint_is_order_independent_and_changes_with_a_pair(self):
        findings = [
            {"git_file": "router.yml", "item": "key one flags metadata_tags"},
            {"git_file": "router.yml", "item": "key two flags router_settings"},
            {"git_file": "other.yml", "item": "key three flags object_permission"},
            {"git_file": "router.yml", "item": "key one flags metadata_tags"},
        ]
        first = MODULE.drift_notification_summary(findings)
        reversed_result = MODULE.drift_notification_summary(list(reversed(findings)))
        changed = MODULE.drift_notification_summary(
            [
                *findings[:2],
                {"git_file": "other.yml", "item": "key changed flags object_permission"},
            ]
        )

        self.assertEqual(first["fingerprint"], reversed_result["fingerprint"])
        self.assertEqual(first["total"], 3)
        self.assertEqual(len(first["items"]), 3)
        self.assertNotEqual(first["fingerprint"], changed["fingerprint"])


if __name__ == "__main__":
    unittest.main()
