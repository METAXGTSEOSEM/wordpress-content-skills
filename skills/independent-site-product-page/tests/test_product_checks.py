"""Deterministic tests against synthetic inputs; not live agent behavior tests."""
import copy
import importlib.util
import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("product_checks", ROOT / "scripts/product_checks.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


class ProductChecksTests(unittest.TestCase):
    def setUp(self):
        self.record = json.loads((ROOT / "tests/fixtures/structured-record.json").read_text())

    def test_metric_tonne(self):
        self.assertEqual(checks.convert(160, "metric_tonne", "kg"), Decimal("160000"))
        self.assertEqual(checks.convert(160, "metric_tonne", "us_short_ton").quantize(Decimal("0.01")), Decimal("176.37"))

    def test_pounds(self):
        self.assertEqual(checks.convert(160, "metric_tonne", "lb").quantize(Decimal("1")), Decimal("352740"))

    def test_long_ton(self):
        self.assertEqual(checks.convert(1, "imperial_long_ton", "lb"), Decimal("2240"))

    def test_length(self):
        self.assertEqual(checks.convert(2, "in", "mm"), Decimal("50.8"))

    def test_ambiguous_ton(self):
        with self.assertRaises(ValueError):
            checks.convert(160, "ton", "kg")

    def test_quantity_mismatch(self):
        with self.assertRaises(ValueError):
            checks.convert(160, "kg", "mm")

    def test_force_not_supported(self):
        with self.assertRaises(ValueError):
            checks.convert(160, "kg", "lbf")

    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            checks.convert("NaN", "kg", "lb")

    def test_hash_duplicate(self):
        with tempfile.TemporaryDirectory() as td:
            a, b = Path(td) / "a", Path(td) / "b"
            a.write_bytes(b"synthetic-a")
            b.write_bytes(b"synthetic-a")
            self.assertEqual(checks.sha256_file(a), checks.sha256_file(b))
            b.write_bytes(b"synthetic-b")
            self.assertNotEqual(checks.sha256_file(a), checks.sha256_file(b))

    def test_structural_fixture(self):
        self.assertEqual(checks.check_record(self.record), [])

    def test_url_change(self):
        self.record["proposed_url"] += "new/"
        self.assertIn("URL_MIGRATION_UNPLANNED", checks.check_record(self.record))

    def test_fact_drift(self):
        self.record["protected_facts_after"]["load"] = "180 metric_tonne"
        self.assertIn("PROTECTED_FACT_CHANGED", checks.check_record(self.record))

    def test_missing_image(self):
        self.record["images"].pop()
        self.assertIn("IMAGE_MAPPING_INCOMPLETE", checks.check_record(self.record))

    def test_missing_alt(self):
        self.record["images"][0]["alt"] = ""
        self.assertIn("IMAGE_ALT_MISSING", checks.check_record(self.record))

    def test_duplicate_image_identifier(self):
        self.record["images"][1]["image_id"] = "1"
        self.assertIn("IMAGE_MAPPING_INCOMPLETE", checks.check_record(self.record))

    def test_unsupported_claim(self):
        self.record["claims"][0]["grade"] = "C"
        self.assertIn("UNSUPPORTED_FACT", checks.check_record(self.record))

    def test_conflicting_claim(self):
        self.record["claims"][0]["conflict"] = True
        self.assertIn("UNSUPPORTED_FACT", checks.check_record(self.record))

    def test_unverified_link(self):
        self.record["links"][0]["verification_status"] = "UNKNOWN"
        self.assertIn("UNVERIFIED_LINK", checks.check_record(self.record))

    def test_cross_project(self):
        self.record["owners"][0]["project_id"] = "synthetic-project-b"
        self.assertIn("CROSS_PROJECT_RECORD", checks.check_record(self.record))

    def test_owner_conflict(self):
        owner = copy.deepcopy(self.record["owners"][0])
        owner["owner_url"] = "https://example.invalid/products/machine-b/"
        self.record["owners"].append(owner)
        self.assertIn("PUBLISHED_OWNER_CONFLICT", checks.check_record(self.record))

    def test_draft_owner_not_conflict(self):
        owner = copy.deepcopy(self.record["owners"][0])
        owner["status"] = "DRAFT"
        owner["owner_url"] = "https://example.invalid/products/machine-b/"
        self.record["owners"].append(owner)
        self.assertNotIn("PUBLISHED_OWNER_CONFLICT", checks.check_record(self.record))

    def test_language_and_independent_review(self):
        self.record["editorial_decision"] = "PASS"
        self.assertIn("FALSE_REVIEW_PASS", checks.check_record(self.record))

    def test_critical_gap(self):
        self.record["editorial_decision"] = "PASS"
        self.record["critical_evidence_gap"] = True
        self.assertIn("CRITICAL_EVIDENCE_GAP", checks.check_record(self.record))


if __name__ == "__main__":
    unittest.main()
