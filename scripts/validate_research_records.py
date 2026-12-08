"""Validate benchmark research records without network access."""

import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "shared/benchmarks"

OBSERVATION_FIELDS = (
    "benchmark_id",
    "inspected_url",
    "checked_date",
    "business_model",
    "page_type",
    "research_dimension",
    "observed_pattern",
    "evidence_source",
    "measurement_status",
    "applicability",
    "limitations",
    "observation_id",
    "project_id",
    "task_id",
    "source_url",
    "inspection_method",
    "inspection_status",
)

TRANSFER_FIELDS = (
    "record_id",
    "objective",
    "research_track",
    "research_mode",
    "source_url",
    "inspected_page_url",
    "reference_tier",
    "reference_role",
    "inspection_status",
    "inspection_date",
    "observed_method",
    "target_application",
    "decision",
    "required_adaptation",
    "evidence_limitations",
    "project_id",
    "task_id",
    "objective_id",
    "observation_id",
    "benchmark_id",
    "inspection_method",
    "evidence_reference",
)

TRACKS = {
    "DOMAIN_RESEARCH",
    "METHOD_RESEARCH",
    "OPEN_DISCOVERY",
}

MODES = {
    "INDUSTRY_SPECIFIC",
    "BUSINESS_MODEL",
    "CROSS_INDUSTRY",
    "CROSS_MODEL",
    "OPEN_DISCOVERY",
}

ROLES = {
    "DOMAIN_TERMINOLOGY",
    "PRODUCT_NAMING",
    "TECHNICAL_PRESENTATION",
    "EDITORIAL_STRUCTURE",
    "INFORMATION_ARCHITECTURE",
    "KEYWORD_ARCHITECTURE",
    "VISUAL_LAYOUT",
    "BUYER_EDUCATION",
    "CONVERSION_METHOD",
    "BRAND_EXPRESSION",
    "ACCESSIBILITY",
    "TECHNICAL_IMPLEMENTATION",
}

OBSERVATION_STATES = {
    "INSPECTED",
    "INACCESSIBLE",
    "CANDIDATE",
}

TRANSFER_STATES = OBSERVATION_STATES | {
    "VERIFIED_CACHE",
}

DECISIONS = {
    "ADOPT",
    "ADAPT",
    "REJECT",
    "UNVERIFIED",
}

IDENTIFIER = re.compile(
    r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}"
)


class RecordValidationError(ValueError):
    """Invalid research record structure or relationship."""


def require(condition, message):
    if not condition:
        raise RecordValidationError(message)


def read_records(path, expected_fields):
    path = Path(path)

    require(
        path.is_file() and not path.is_symlink(),
        f"Missing or invalid CSV file: {path.name}"
    )

    with path.open(
        encoding="utf-8-sig",
        newline=""
    ) as handle:

        reader = csv.reader(handle, strict=True)
        header = next(reader, None)

        require(
            header == list(expected_fields),
            f"Invalid CSV header: {path.name}"
        )

        records = []

        for number, row in enumerate(reader, 2):
            require(
                len(row) == len(expected_fields),
                f"{path.name}: invalid row width at record {number}"
            )

            records.append({
                key: value.strip()
                for key, value in zip(expected_fields, row)
            })

    return records


def load_registry(path):
    registry = {}

    with Path(path).open(
        encoding="utf-8-sig",
        newline=""
    ) as handle:

        reader = csv.DictReader(handle)

        require(
            reader.fieldnames
            and {"benchmark_id", "original_url"}
            <= set(reader.fieldnames),
            "Registry is missing required fields"
        )

        for row in reader:
            identifier = row["benchmark_id"]

            require(
                bool(identifier)
                and identifier not in registry,
                "Invalid or duplicate registry identifier"
            )

            registry[identifier] = row

    require(registry, "Empty benchmark registry")

    return registry


def check_required(row, fields):
    for field in fields:
        require(
            bool(row[field]),
            f"Missing required field: {field}"
        )


def check_identifier(value, field):
    require(
        bool(IDENTIFIER.fullmatch(value)),
        f"Invalid identifier: {field}"
    )


def check_date(value, field):
    require(
        bool(re.fullmatch(
            r"\d{4}-\d{2}-\d{2}", value
        )),
        f"Invalid date format: {field}"
    )

    try:
        result = date.fromisoformat(value)
    except ValueError:
        raise RecordValidationError(
            f"Invalid calendar date: {field}"
        ) from None

    require(
        result <= date.today(),
        f"Future inspection date: {field}"
    )


def check_url(value, field):
    require(
        bool(value)
        and not any(
            char.isspace() or ord(char) < 32
            for char in value
        ),
        f"Invalid URL: {field}"
    )

    try:
        parsed = urlsplit(value)

        require(
            parsed.scheme in {"http", "https"}
            and bool(parsed.hostname)
            and parsed.username is None
            and parsed.password is None,
            f"Invalid HTTP source URL: {field}"
        )

        # Accessing port also validates its range.
        parsed.port

    except ValueError:
        raise RecordValidationError(
            f"Invalid URL: {field}"
        ) from None


def check_benchmark(row, registry):
    identifier = row["benchmark_id"]

    if not identifier:
        return

    require(
        identifier in registry,
        "Unknown benchmark_id"
    )

    registered = registry[identifier]

    allowed_urls = {
        registered["original_url"],
        registered.get("canonical_url", ""),
    }

    require(
        row["source_url"] in allowed_urls,
        "Source URL does not match benchmark_id"
    )


def validate_observations(rows, registry):
    observations = {}

    for number, row in enumerate(rows, 2):

        try:
            check_required(row, (
                "observation_id",
                "project_id",
                "task_id",
                "source_url",
                "inspection_status",
            ))

            for field in (
                "observation_id",
                "project_id",
                "task_id",
            ):
                check_identifier(row[field], field)

            identifier = row["observation_id"]

            require(
                identifier not in observations,
                "Duplicate observation_id"
            )

            check_url(
                row["source_url"], "source_url"
            )

            check_benchmark(row, registry)

            status = row["inspection_status"]

            require(
                status in OBSERVATION_STATES,
                "Unknown observation inspection_status"
            )

            if row["inspected_url"]:
                check_url(
                    row["inspected_url"],
                    "inspected_url"
                )

            if row["checked_date"]:
                check_date(
                    row["checked_date"],
                    "checked_date"
                )

            if status == "INSPECTED":
                check_required(row, (
                    "inspected_url",
                    "checked_date",
                    "inspection_method",
                    "observed_pattern",
                    "evidence_source",
                ))

            elif status == "INACCESSIBLE":
                check_required(row, (
                    "checked_date",
                    "inspection_method",
                    "limitations",
                ))

                require(
                    not row["observed_pattern"],
                    "Inaccessible observation claims findings"
                )

            elif status == "CANDIDATE":
                require(
                    not row["observed_pattern"]
                    and not row["inspected_url"]
                    and not row["checked_date"]
                    and not row["inspection_method"],
                    "Candidate claims completed inspection"
                )

            observations[identifier] = row

        except RecordValidationError as error:
            raise RecordValidationError(
                f"Observation record {number}: {error}"
            ) from None

    return observations


def validate_transfers(rows, observations, registry):
    seen = set()

    for number, row in enumerate(rows, 2):

        try:
            check_required(row, (
                "record_id",
                "project_id",
                "task_id",
                "objective_id",
                "objective",
                "research_track",
                "research_mode",
                "source_url",
                "reference_tier",
                "reference_role",
                "inspection_status",
                "decision",
            ))

            for field in (
                "record_id",
                "project_id",
                "task_id",
                "objective_id",
            ):
                check_identifier(row[field], field)

            require(
                row["record_id"] not in seen,
                "Duplicate transfer record_id"
            )

            seen.add(row["record_id"])

            require(
                row["research_track"] in TRACKS,
                "Unknown research track"
            )

            modes = row["research_mode"].split(";")

            require(
                all(mode in MODES for mode in modes)
                and len(modes) == len(set(modes)),
                "Unknown or duplicate research mode"
            )

            require(
                row["reference_role"] in ROLES,
                "Unknown reference role"
            )

            require(
                row["reference_tier"]
                in {"0", "1", "2", "3", "4"},
                "Invalid reference tier"
            )

            check_url(row["source_url"], "source_url")
            check_benchmark(row, registry)

            if row["inspected_page_url"]:
                check_url(
                    row["inspected_page_url"],
                    "inspected_page_url"
                )

            if row["inspection_date"]:
                check_date(
                    row["inspection_date"],
                    "inspection_date"
                )

            status = row["inspection_status"]
            decision = row["decision"]

            require(
                status in TRANSFER_STATES,
                "Unknown transfer inspection_status"
            )

            require(
                decision in DECISIONS,
                "Unknown transfer decision"
            )

            observation_id = row["observation_id"]
            observation = None

            if observation_id:
                check_identifier(
                    observation_id, "observation_id"
                )

                require(
                    observation_id in observations,
                    "Unknown observation_id"
                )

                observation = observations[observation_id]

                require(
                    observation["project_id"]
                    == row["project_id"],
                    "Cross-project observation reference"
                )

                pairs = (
                    ("source_url", "source_url"),
                    ("benchmark_id", "benchmark_id"),
                    ("inspected_page_url", "inspected_url"),
                    ("inspection_date", "checked_date"),
                    ("inspection_method", "inspection_method"),
                    ("evidence_reference", "evidence_source"),
                )

                for transfer_field, observation_field in pairs:
                    require(
                        row[transfer_field]
                        == observation[observation_field],
                        f"Observation mismatch: {transfer_field}"
                    )

                expected_status = (
                    "INSPECTED"
                    if status == "VERIFIED_CACHE"
                    else status
                )

                require(
                    observation["inspection_status"]
                    == expected_status,
                    "Observation inspection status mismatch"
                )

            if status in {"INSPECTED", "VERIFIED_CACHE"}:
                require(
                    observation is not None,
                    "Inspected transfer has no observation"
                )

            elif status == "INACCESSIBLE":
                check_required(row, (
                    "inspection_date",
                    "inspection_method",
                    "evidence_limitations",
                ))

                require(
                    not row["observed_method"],
                    "Inaccessible transfer claims observed method"
                )

            elif status == "CANDIDATE":
                require(
                    not row["observed_method"]
                    and not row["inspection_date"]
                    and not row["inspection_method"]
                    and not row["inspected_page_url"],
                    "Candidate transfer claims inspection"
                )

            if decision in {"ADOPT", "ADAPT"}:
                require(
                    observation is not None
                    and status in {
                        "INSPECTED",
                        "VERIFIED_CACHE",
                    },
                    "Adopted method lacks inspected evidence"
                )

                check_required(row, (
                    "observed_method",
                    "target_application",
                    "evidence_reference",
                ))

            if decision == "ADAPT":
                check_required(row, (
                    "required_adaptation",
                ))

            if decision in {"REJECT", "UNVERIFIED"}:
                check_required(row, (
                    "evidence_limitations",
                ))

        except RecordValidationError as error:
            raise RecordValidationError(
                f"Transfer record {number}: {error}"
            ) from None

    return len(rows)


def validate_public_templates():
    observations = read_records(
        SOURCE / "benchmark-observations.csv",
        OBSERVATION_FIELDS,
    )

    transfers = read_records(
        SOURCE / "method-transfer-record.csv",
        TRANSFER_FIELDS,
    )

    require(
        not observations,
        "Public observation template must be header-only"
    )

    require(
        not transfers,
        "Public transfer template must be header-only"
    )

    print("PASS: Public observation template is header-only")
    print("PASS: Public transfer template is header-only")


def validate_private_records(
    observation_path,
    transfer_path,
    registry_path
):
    registry = load_registry(registry_path)

    observations = validate_observations(
        read_records(
            observation_path,
            OBSERVATION_FIELDS
        ),
        registry,
    )

    count = validate_transfers(
        read_records(
            transfer_path,
            TRANSFER_FIELDS
        ),
        observations,
        registry,
    )

    print(
        f"PASS: {len(observations)} observation records"
    )

    print(
        f"PASS: {count} method transfer records"
    )

    print(
        "Structural validation only; evidence authenticity "
        "and method suitability require actual review."
    )


def main():
    parser = argparse.ArgumentParser(
        description=__doc__
    )

    parser.add_argument(
        "--templates",
        action="store_true"
    )

    parser.add_argument(
        "--observations",
        type=Path
    )

    parser.add_argument(
        "--transfers",
        type=Path
    )

    parser.add_argument(
        "--registry",
        type=Path,
        default=SOURCE / "benchmark-registry.csv"
    )

    args = parser.parse_args()

    try:
        if args.templates:
            require(
                args.observations is None
                and args.transfers is None,
                "Do not combine template and private record modes"
            )

            validate_public_templates()

        else:
            require(
                args.observations is not None
                and args.transfers is not None,
                "Both private record files are required"
            )

            validate_private_records(
                args.observations,
                args.transfers,
                args.registry,
            )

    except (
        RecordValidationError,
        OSError,
        UnicodeError,
        csv.Error,
    ) as error:
        print(
            f"FAIL: {error}",
            file=sys.stderr
        )

        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
