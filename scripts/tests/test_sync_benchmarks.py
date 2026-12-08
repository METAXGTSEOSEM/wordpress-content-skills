"""Offline regression tests for benchmark synchronization."""

import contextlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "sync_benchmarks.py"
)

SPEC = importlib.util.spec_from_file_location(
    "sync_benchmarks", SCRIPT
)

sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


class BenchmarkSyncTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.root = Path(self.temp.name)
        self.source = self.root / "shared/benchmarks"
        self.source.mkdir(parents=True)

        self.files = {
            "README.md": "Synthetic benchmark library\n",
            "benchmark-registry.csv": "id,url\n",
        }

        for name, content in self.files.items():
            (self.source / name).write_text(
                content, encoding="utf-8"
            )

        self.modules = [
            {
                "id": "test-skill-a",
                "status": "available",
                "path": "skills/test-skill-a",
            },
            {
                "id": "test-skill-b",
                "status": "available",
                "path": "skills/test-skill-b",
            },
        ]

        self.save_catalog()

        self.destinations = []

        for module in self.modules:
            skill = self.root / module["path"]

            destination = (
                skill / "references/shared-benchmarks"
            )

            destination.mkdir(parents=True)

            (skill / "SKILL.md").write_text(
                "Read references/shared-benchmarks/README.md\n",
                encoding="utf-8"
            )

            for name, content in self.files.items():
                (destination / name).write_text(
                    content, encoding="utf-8"
                )

            self.destinations.append(destination)

        self.patch_root = patch.object(
            sync, "ROOT", self.root
        )

        self.patch_source = patch.object(
            sync, "SOURCE", self.source
        )

        self.patch_root.start()
        self.patch_source.start()

        self.addCleanup(self.patch_root.stop)
        self.addCleanup(self.patch_source.stop)

    def save_catalog(self):
        (self.root / "catalog.json").write_text(
            json.dumps({"modules": self.modules}),
            encoding="utf-8"
        )

    def run_sync(self, write=False):
        with contextlib.redirect_stdout(io.StringIO()):
            sync.synchronize(write=write)

    def test_01_explicit_runtime_error(self):
        with self.assertRaises(sync.BenchmarkIntegrityError):
            sync.require(False, "Synthetic failure")

    def test_02_optimized_python_error(self):
        code = """
import runpy
import sys

module = runpy.run_path(sys.argv[1])

try:
    module["require"](False, "expected failure")
except module["BenchmarkIntegrityError"]:
    sys.exit(0)

sys.exit(1)
"""
        result = subprocess.run(
            [sys.executable, "-O", "-B", "-c",
             code, str(SCRIPT)],
            capture_output=True,
            text=True
        )

        self.assertEqual(
            result.returncode, 0, result.stderr
        )

    def test_03_ignored_macos_metadata(self):
        self.assertTrue(sync.ignored(".DS_Store"))
        self.assertTrue(sync.ignored("._README.md"))
        self.assertFalse(sync.ignored("README.md"))

        (self.source / "._README.md").touch()
        (self.destinations[0] / ".DS_Store").touch()

        self.run_sync()

    def test_04_valid_snapshots(self):
        self.run_sync()

    def test_05_missing_snapshot_file(self):
        (self.destinations[0] / "README.md").unlink()

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync()

    def test_06_stale_snapshot_file(self):
        (self.destinations[0] / "README.md").write_text(
            "Unexpected content"
        )

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync()

    def test_07_unknown_file_preserved(self):
        extra = self.destinations[0] / "private-record.csv"
        extra.write_text("Synthetic private data")

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync(write=True)

        self.assertEqual(
            extra.read_text(), "Synthetic private data"
        )

    def test_08_global_preflight_before_copy(self):
        first = self.destinations[0] / "README.md"
        first.write_text("Stale snapshot")

        extra = self.destinations[1] / "unexpected.txt"
        extra.write_text("Do not delete")

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync(write=True)

        self.assertEqual(
            first.read_text(), "Stale snapshot"
        )

        self.assertTrue(extra.exists())

    def test_09_source_symlink_rejected(self):
        target = self.source / "README.md"
        target.unlink()

        external = self.root / "external.txt"
        external.write_text("External content")

        target.symlink_to(external)

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync(write=True)

        self.assertEqual(
            external.read_text(), "External content"
        )

    def test_10_destination_symlink_rejected(self):
        target = self.destinations[0] / "README.md"
        target.unlink()

        external = self.root / "external.txt"
        external.write_text("Do not overwrite")

        target.symlink_to(external)

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync(write=True)

        self.assertEqual(
            external.read_text(), "Do not overwrite"
        )

    def test_11_parent_symlink_rejected(self):
        references = self.destinations[0].parent
        moved = self.root / "moved-references"

        references.rename(moved)

        references.symlink_to(
            moved, target_is_directory=True
        )

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync(write=True)

    def test_12_invalid_module_path_rejected(self):
        self.modules[0]["path"] = "../external"
        self.save_catalog()

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync(write=True)

    def test_13_duplicate_module_rejected(self):
        self.modules.append(dict(self.modules[0]))
        self.save_catalog()

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync(write=True)

    def test_14_missing_routing_entry(self):
        entry = (
            self.root
            / self.modules[0]["path"]
            / "SKILL.md"
        )

        entry.write_text("Missing benchmark integration")

        with self.assertRaises(sync.BenchmarkIntegrityError):
            self.run_sync(write=True)

    def test_15_repair_missing_and_stale_files(self):
        target = self.destinations[0] / "README.md"
        target.unlink()

        stale = (
            self.destinations[1] / "benchmark-registry.csv"
        )

        stale.write_text("Stale content")

        self.run_sync(write=True)
        self.run_sync()

        self.assertEqual(
            target.read_bytes(),
            (self.source / "README.md").read_bytes()
        )

        self.assertEqual(
            stale.read_bytes(),
            (self.source / "benchmark-registry.csv").read_bytes()
        )

    def test_16_idempotent_sync(self):
        before = {
            path: path.stat().st_mtime_ns
            for destination in self.destinations
            for path in destination.iterdir()
        }

        self.run_sync(write=True)
        self.run_sync(write=True)

        after = {
            path: path.stat().st_mtime_ns
            for destination in self.destinations
            for path in destination.iterdir()
        }

        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
