import argparse
import csv
import json
import shutil
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "shared" / "benchmarks"

def validate_registry():
    with (SOURCE / "benchmark-registry.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        rows = list(csv.DictReader(handle))

    assert rows, "Empty registry"
    ids = [r["benchmark_id"] for r in rows]
    urls = [r["original_url"] for r in rows]

    assert all(ids), "Missing benchmark identifier"
    assert len(ids) == len(set(ids)), "Duplicate benchmark ID"
    assert len(urls) == len(set(urls)), "Duplicate benchmark URL"

    counts = Counter()
    for row in rows:
        parsed = urlsplit(row["original_url"])
        assert parsed.scheme in {"http", "https"} and parsed.hostname
        assert not parsed.username and not parsed.password
        groups = row["source_groups"].split(";")
        assert len(groups) == len(set(groups)), "Duplicate group"
        counts.update(groups)

    initial = json.loads(
        (SOURCE / "initial-memberships.json").read_text()
    )
    actual = {
        (row["original_url"], group)
        for row in rows
        for group in row["source_groups"].split(";")
    }

    for group, members in initial.items():
        for url in members:
            assert (url, group) in actual, f"Missing baseline: {url} {group}"

    print(f"PASS: {len(rows)} unique benchmark URLs")
    for group, count in sorted(counts.items()):
        print(f"  {group}: {count}")

def synchronize(write=False):
    catalog = json.loads((ROOT / "catalog.json").read_text())
    files = sorted(
        p for p in SOURCE.iterdir()
        if p.is_file()
        and not p.name.startswith("._")
        and p.name != ".DS_Store"
    )

    for module in catalog["modules"]:
        if module["status"] != "available":
            continue

        skill = ROOT / module["path"]
        destination = skill / "references" / "shared-benchmarks"

        assert destination.resolve().is_relative_to(skill.resolve())
        assert not destination.is_symlink()

        if write:
            destination.mkdir(parents=True, exist_ok=True)
            for source in files:
                target = destination / source.name
                assert not target.is_symlink()
                shutil.copyfile(source, target)

        assert destination.is_dir(), f"Missing snapshot: {module['id']}"

        expected = {p.name for p in files}
        actual = {p.name for p in destination.iterdir()
                  if p.name != ".DS_Store" and not p.name.startswith("._")}

        assert actual == expected, f"Snapshot file mismatch: {module['id']}"

        for source in files:
            assert (destination / source.name).read_bytes() == source.read_bytes(), \
                f"Stale snapshot: {module['id']}/{source.name}"

        entry = (skill / "SKILL.md").read_text()
        assert "references/shared-benchmarks/README.md" in entry, \
            f"Missing routing integration: {module['id']}"

        print(f"PASS: {module['id']} standalone benchmark snapshot")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    validate_registry()
    synchronize(write=args.write)
