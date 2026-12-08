import argparse
import csv
import json
import shutil
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "shared" / "benchmarks"


class BenchmarkIntegrityError(RuntimeError):
    """Benchmark integrity validation failure."""


def require(condition, message):
    if not condition:
        raise BenchmarkIntegrityError(message)


def ignored(name):
    return name == ".DS_Store" or name.startswith("._")


def checked_path(path):
    relative = path.relative_to(ROOT)
    current = ROOT

    for part in relative.parts:
        current = current / part
        require(
            not current.is_symlink(),
            f"Symbolic link is not permitted: {current}"
        )

    return path


def validate_registry():
    with (SOURCE / "benchmark-registry.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        rows = list(csv.DictReader(handle))

    require(rows, 'Empty registry')
    ids = [r["benchmark_id"] for r in rows]
    urls = [r["original_url"] for r in rows]

    require(all(ids), 'Missing benchmark identifier')
    require(len(ids) == len(set(ids)), 'Duplicate benchmark ID')
    require(len(urls) == len(set(urls)), 'Duplicate benchmark URL')

    counts = Counter()
    for row in rows:
        parsed = urlsplit(row["original_url"])
        require(parsed.scheme in {'http', 'https'} and parsed.hostname, 'Benchmark integrity check failed')
        require(not parsed.username and (not parsed.password), 'Benchmark integrity check failed')
        groups = row["source_groups"].split(";")
        require(len(groups) == len(set(groups)), 'Duplicate group')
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
            require((url, group) in actual, f'Missing baseline: {url} {group}')

    print(f"PASS: {len(rows)} unique benchmark URLs")
    for group, count in sorted(counts.items()):
        print(f"  {group}: {count}")

def generate_website_directory(write=False):
    with (SOURCE / "benchmark-registry.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        rows = list(csv.DictReader(handle))

    labels = {
        "B2B_STANDARD": "B2B Standard Product Websites",
        "B2B_CUSTOM": "B2B Custom Product Websites",
        "B2C_ECOMMERCE": "B2C Ecommerce Websites",
        "HEAVY_INDUSTRIAL_EQUIPMENT": "Heavy Industrial Equipment Websites",
    }

    groups = {}

    for row in rows:
        for group in row["source_groups"].split(";"):
            groups.setdefault(group, []).append(row["original_url"])

    ordered_groups = [
        group for group in labels if group in groups
    ] + sorted(set(groups) - set(labels))

    memberships = sum(len(urls) for urls in groups.values())

    lines = [
        "# Global Benchmark Websites",
        "",
        f"**{len(rows)} unique websites across {len(groups)} reference groups.**",
        "",
        f"Total group memberships: {memberships}.",
        "",
        "Generated from the [benchmark registry](benchmark-registry.csv).",
        "Do not edit this directory manually.",
        "",
        "These are candidate research references, not verified performance leaders.",
        "Existing Skill-specific benchmark strategies remain unchanged.",
        "",
        "## Reference groups",
        "",
        "| Group | Websites |",
        "|---|---:|",
    ]

    for group in ordered_groups:
        label = labels.get(group, group.replace("_", " ").title())
        lines.append(f"| {label} | {len(groups[group])} |")

    lines.extend([
        "",
        "A website may belong to more than one reference group.",
        "",
    ])

    for group in ordered_groups:
        label = labels.get(group, group.replace("_", " ").title())
        urls = groups[group]

        lines.extend([
            f"## {label} ({len(urls)})",
            "",
        ])

        for url in urls:
            lines.append(f"- [{url}]({url})")

        lines.append("")

    lines.extend([
        "## Research guidance",
        "",
        "- [Business model routing](business-model-routing.md)",
        "- [Page type routing](page-type-routing.md)",
        "- [Benchmark selection](benchmark-selection.md)",
        "- [Research dimensions](research-dimensions.md)",
        "- [Source governance](source-governance.md)",
        "",
    ])

    generated = ("\n".join(lines).rstrip() + "\n").encode("utf-8")
    target = SOURCE / "BENCHMARK-WEBSITES.md"

    if write:
        target.write_bytes(generated)

    require(target.exists(), 'Missing website directory')
    require(target.read_bytes() == generated, 'Stale website directory')

    print(f"PASS: Website directory contains {len(rows)} unique URLs")


def synchronize(write=False):
    checked_path(SOURCE)

    catalog = json.loads(
        checked_path(ROOT / "catalog.json").read_text(
            encoding="utf-8"
        )
    )

    files = []

    for source in sorted(SOURCE.iterdir()):
        if ignored(source.name):
            continue

        checked_path(source)

        require(
            source.is_file(),
            f"Unexpected canonical entry: {source}"
        )

        files.append(source)

    require(files, "Empty canonical benchmark directory")

    expected = {source.name for source in files}
    destinations = []
    seen = set()

    # Validate all destinations before copying any snapshots.

    for module in catalog["modules"]:
        if module["status"] != "available":
            continue

        module_id = module["id"]

        require(
            module["path"] == "skills/" + module_id,
            f"Unexpected module path: {module_id}"
        )

        skill = checked_path(ROOT / module["path"])

        require(
            skill.resolve().is_relative_to(
                (ROOT / "skills").resolve()
            ),
            f"Module outside skills directory: {module_id}"
        )

        require(
            module_id not in seen,
            f"Duplicate module: {module_id}"
        )

        seen.add(module_id)

        destination = checked_path(
            skill / "references" / "shared-benchmarks"
        )

        require(
            destination.resolve().is_relative_to(
                skill.resolve()
            ),
            f"Unsafe snapshot path: {module_id}"
        )

        entry = checked_path(skill / "SKILL.md")

        require(
            entry.is_file(),
            f"Missing Skill entry: {module_id}"
        )

        entry_text = entry.read_text(encoding="utf-8")

        require(
            "references/shared-benchmarks/README.md"
            in entry_text,
            f"Missing routing integration: {module_id}"
        )

        if destination.exists():
            require(
                destination.is_dir(),
                f"Invalid snapshot directory: {module_id}"
            )

            actual = {
                item.name
                for item in destination.iterdir()
                if not ignored(item.name)
            }

            extras = actual - expected

            require(
                not extras,
                f"Unexpected snapshot entries in {module_id}: "
                f"{', '.join(sorted(extras))}. "
                "Review manually; no files were removed."
            )

            for name in actual:
                target = checked_path(destination / name)
                require(
                    target.is_file(),
                    f"Unexpected snapshot file type: {target}"
                )

        elif not write:
            raise BenchmarkIntegrityError(
                f"Missing snapshot: {module_id}"
            )

        destinations.append((module_id, destination))

    require(destinations, "No available modules found")

    for module_id, destination in destinations:

        if write:
            destination.mkdir(parents=True, exist_ok=True)

            for source in files:
                target = checked_path(
                    destination / source.name
                )

                if (
                    not target.exists()
                    or target.read_bytes() != source.read_bytes()
                ):
                    shutil.copyfile(source, target)

        actual = {
            item.name
            for item in destination.iterdir()
            if not ignored(item.name)
        }

        require(
            actual == expected,
            f"Snapshot file mismatch: {module_id}"
        )

        for source in files:
            target = checked_path(
                destination / source.name
            )

            require(
                target.read_bytes() == source.read_bytes(),
                f"Stale snapshot: {module_id}/{source.name}"
            )

        print(
            f"PASS: {module_id} standalone benchmark snapshot"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    checked_path(SOURCE)

    for item in SOURCE.iterdir():
        if not ignored(item.name):
            checked_path(item)

    validate_registry()
    generate_website_directory(write=args.write)
    synchronize(write=args.write)
