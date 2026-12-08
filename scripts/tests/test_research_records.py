"""Offline regression tests for research record validation."""

import contextlib
import csv
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "validate_research_records.py"
)

SPEC = importlib.util.spec_from_file_location(
    "validate_research_records", SCRIPT
)

validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ResearchRecordTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.root = Path(self.temp.name)

        self.registry = {
            "BM-SYNTHETIC": {
                "benchmark_id": "BM-SYNTHETIC",
                "original_url": "https://source.example.invalid/",
                "canonical_url": "",
            }
        }

        self.observation = {
            field: ""
            for field in validator.OBSERVATION_FIELDS
        }

        self.observation.update({
            "benchmark_id": "BM-SYNTHETIC",
            "observation_id": "OBS-001",
            "project_id": "PROJECT-A",
            "task_id": "TASK-001",
            "source_url": "https://source.example.invalid/",
            "inspected_url": (
                "https://source.example.invalid/product/"
            ),
            "checked_date": "2026-01-01",
            "inspection_method": "SYNTHETIC_FIXTURE",
            "inspection_status": "INSPECTED",
            "observed_pattern": "Grouped technical information",
            "evidence_source": "fixture:page-001",
            "business_model": "B2B_CUSTOM",
            "page_type": "PRODUCT",
            "research_dimension": "Information Architecture",
            "measurement_status": "NOT_MEASURED",
            "applicability": "Industrial product presentation",
            "limitations": "Synthetic test evidence only",
        })

        self.transfer = {
            field: ""
            for field in validator.TRANSFER_FIELDS
        }

        self.transfer.update({
            "record_id": "TRANSFER-001",
            "project_id": "PROJECT-A",
            "task_id": "TASK-001",
            "objective_id": "OBJECTIVE-001",
            "objective": "Improve information structure",
            "observation_id": "OBS-001",
            "benchmark_id": "BM-SYNTHETIC",
            "research_track": "METHOD_RESEARCH",
            "research_mode": "CROSS_INDUSTRY",
            "source_url": self.observation["source_url"],
            "inspected_page_url": (
                self.observation["inspected_url"]
            ),
            "reference_tier": "3",
            "reference_role": "INFORMATION_ARCHITECTURE",
            "inspection_status": "INSPECTED",
            "inspection_date": "2026-01-01",
            "inspection_method": "SYNTHETIC_FIXTURE",
            "observed_method": "Grouped technical information",
            "target_application": "Product content structure",
            "decision": "ADOPT",
            "evidence_reference": "fixture:page-001",
            "evidence_limitations": (
                "Synthetic evidence; no performance claims"
            ),
        })

    def observations(self, rows=None):
        if rows is None:
            rows = [self.observation]

        return validator.validate_observations(
            rows, self.registry
        )

    def transfers(self, rows=None):
        if rows is None:
            rows = [self.transfer]

        return validator.validate_transfers(
            rows,
            self.observations(),
            self.registry,
        )

    def write_csv(self, path, fields, rows=()):
        with path.open(
            "w", encoding="utf-8", newline=""
        ) as handle:

            writer = csv.writer(handle)
            writer.writerow(fields)
            writer.writerows(rows)

    # Valid scenarios.

    def test_01_valid_observation(self):
        result = self.observations()
        self.assertIn("OBS-001", result)

    def test_02_valid_adopt(self):
        self.assertEqual(self.transfers(), 1)

    def test_03_valid_adapt(self):
        self.transfer["decision"] = "ADAPT"
        self.transfer["required_adaptation"] = (
            "Replace retail purchase flow with quotation flow"
        )
        self.assertEqual(self.transfers(), 1)

    def test_04_valid_cache_reuse(self):
        self.transfer["inspection_status"] = "VERIFIED_CACHE"
        self.transfer["task_id"] = "TASK-002"

        self.assertEqual(self.transfers(), 1)

    def test_05_valid_external_discovery(self):
        self.observation["benchmark_id"] = ""
        self.transfer["benchmark_id"] = ""
        self.transfer["research_mode"] = (
            "CROSS_INDUSTRY;OPEN_DISCOVERY"
        )

        self.assertEqual(self.transfers(), 1)

    def test_06_valid_candidate_unverified(self):
        self.observation.update({
            "inspection_status": "CANDIDATE",
            "checked_date": "",
            "inspected_url": "",
            "inspection_method": "",
            "observed_pattern": "",
            "evidence_source": "",
        })

        self.transfer.update({
            "inspection_status": "CANDIDATE",
            "inspection_date": "",
            "inspected_page_url": "",
            "inspection_method": "",
            "observed_method": "",
            "evidence_reference": "",
            "decision": "UNVERIFIED",
            "evidence_limitations": "No inspection performed",
        })

        self.assertEqual(self.transfers(), 1)

    # Observation failures.

    def test_07_duplicate_observation_id(self):
        with self.assertRaisesRegex(
            validator.RecordValidationError,
            "Duplicate observation_id"
        ):
            self.observations([
                self.observation,
                dict(self.observation),
            ])

    def test_08_missing_project_identifier(self):
        self.observation["project_id"] = ""

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.observations()

    def test_09_invalid_calendar_date(self):
        self.observation["checked_date"] = "2026-02-30"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.observations()

    def test_10_future_inspection_date(self):
        self.observation["checked_date"] = "9999-01-01"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.observations()

    def test_11_invalid_source_url(self):
        self.observation["source_url"] = "file:///test.txt"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.observations()

    def test_12_unknown_benchmark_id(self):
        self.observation["benchmark_id"] = "BM-UNKNOWN"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.observations()

    def test_13_missing_inspected_evidence(self):
        self.observation["evidence_source"] = ""

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.observations()

    def test_14_candidate_claims_inspection(self):
        self.observation["inspection_status"] = "CANDIDATE"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.observations()

    # Transfer failures.

    def test_15_duplicate_transfer_id(self):
        with self.assertRaisesRegex(
            validator.RecordValidationError,
            "Duplicate transfer record_id"
        ):
            self.transfers([
                self.transfer,
                dict(self.transfer),
            ])

    def test_16_cross_project_reference(self):
        self.transfer["project_id"] = "PROJECT-B"

        with self.assertRaisesRegex(
            validator.RecordValidationError,
            "Cross-project"
        ):
            self.transfers()

    def test_17_unknown_observation(self):
        self.transfer["observation_id"] = "OBS-UNKNOWN"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

    def test_18_adopt_without_observation(self):
        self.transfer["observation_id"] = ""

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

    def test_19_invalid_decision(self):
        self.transfer["decision"] = "APPROVED"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

    def test_20_adapt_without_adjustment(self):
        self.transfer["decision"] = "ADAPT"
        self.transfer["required_adaptation"] = ""

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

    def test_21_invalid_cache_date(self):
        self.transfer["inspection_status"] = "VERIFIED_CACHE"
        self.transfer["inspection_date"] = "2026-01-02"

        with self.assertRaisesRegex(
            validator.RecordValidationError,
            "Observation mismatch"
        ):
            self.transfers()

    def test_22_cache_evidence_mismatch(self):
        self.transfer["inspection_status"] = "VERIFIED_CACHE"
        self.transfer["evidence_reference"] = "fixture:wrong"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

    def test_23_invalid_research_track(self):
        self.transfer["research_track"] = "UNKNOWN_TRACK"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

    def test_24_invalid_or_duplicate_mode(self):
        for value in (
            "UNKNOWN_MODE",
            "CROSS_INDUSTRY;CROSS_INDUSTRY",
        ):
            with self.subTest(value=value):
                self.transfer["research_mode"] = value

                with self.assertRaises(
                    validator.RecordValidationError
                ):
                    self.transfers()

    def test_25_invalid_reference_role_and_tier(self):
        original_role = self.transfer["reference_role"]

        self.transfer["reference_role"] = "UNKNOWN_ROLE"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

        self.transfer["reference_role"] = original_role
        self.transfer["reference_tier"] = "5"

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

    def test_26_reject_without_explanation(self):
        self.transfer["decision"] = "REJECT"
        self.transfer["evidence_limitations"] = ""

        with self.assertRaises(
            validator.RecordValidationError
        ):
            self.transfers()

    # CSV structure and public template protection.

    def test_27_valid_csv_roundtrip(self):
        path = self.root / "observations.csv"
        fields = validator.OBSERVATION_FIELDS

        self.write_csv(
            path,
            fields,
            [[self.observation[f] for f in fields]],
        )

        rows = validator.read_records(path, fields)

        self.assertEqual(rows, [self.observation])

    def test_28_invalid_csv_header(self):
        path = self.root / "invalid.csv"
        self.write_csv(path, ["wrong_header"])

        with self.assertRaises(
            validator.RecordValidationError
        ):
            validator.read_records(
                path, validator.OBSERVATION_FIELDS
            )

    def test_29_invalid_row_width(self):
        path = self.root / "invalid.csv"
        fields = validator.OBSERVATION_FIELDS

        self.write_csv(
            path, fields, [["incomplete"]]
        )

        with self.assertRaises(
            validator.RecordValidationError
        ):
            validator.read_records(path, fields)

    def test_30_missing_csv_file(self):
        with self.assertRaises(
            validator.RecordValidationError
        ):
            validator.read_records(
                self.root / "missing.csv",
                validator.OBSERVATION_FIELDS,
            )

    def prepare_public_templates(self):
        self.write_csv(
            self.root / "benchmark-observations.csv",
            validator.OBSERVATION_FIELDS,
        )

        self.write_csv(
            self.root / "method-transfer-record.csv",
            validator.TRANSFER_FIELDS,
        )

    def test_31_public_templates_header_only(self):
        self.prepare_public_templates()

        with patch.object(
            validator, "SOURCE", self.root
        ):
            with contextlib.redirect_stdout(io.StringIO()):
                validator.validate_public_templates()

    def test_32_public_template_contamination(self):
        for filename, fields, record in (
            (
                "benchmark-observations.csv",
                validator.OBSERVATION_FIELDS,
                self.observation,
            ),
            (
                "method-transfer-record.csv",
                validator.TRANSFER_FIELDS,
                self.transfer,
            ),
        ):
            with self.subTest(filename=filename):
                self.prepare_public_templates()

                self.write_csv(
                    self.root / filename,
                    fields,
                    [[record[f] for f in fields]],
                )

                with patch.object(
                    validator, "SOURCE", self.root
                ):
                    with self.assertRaisesRegex(
                        validator.RecordValidationError,
                        "header-only"
                    ):
                        validator.validate_public_templates()


if __name__ == "__main__":
    unittest.main()
