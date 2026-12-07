"""Optional offline checks for explicit quantities and structured review records.

This does not generate product content, inspect prose, validate factual truth, or
perform independent review. Standard library only. No network or file writes.
"""
import argparse
import hashlib
import json
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path

UNITS = {
    "kg": ("mass", Decimal("1")),
    "metric_tonne": ("mass", Decimal("1000")),
    "lb": ("mass", Decimal("0.45359237")),
    "us_short_ton": ("mass", Decimal("907.18474")),
    "imperial_long_ton": ("mass", Decimal("1016.0469088")),
    "mm": ("length", Decimal("1")),
    "cm": ("length", Decimal("10")),
    "m": ("length", Decimal("1000")),
    "in": ("length", Decimal("25.4")),
    "ft": ("length", Decimal("304.8")),
}


def convert(value, source, target):
    """Return an unrounded Decimal (34-digit working precision).

    Caller must preserve the original and choose appropriate display precision.
    Explicit units only. No ambiguous 'ton', mass/force conversion or guessing.
    """
    if source not in UNITS or target not in UNITS:
        raise ValueError("Unknown or ambiguous unit; use an explicit supported unit")
    q1, f1 = UNITS[source]
    q2, f2 = UNITS[target]
    if q1 != q2:
        raise ValueError("Incompatible quantities")
    try:
        number = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Invalid quantity") from exc
    if not number.is_finite():
        raise ValueError("Nonfinite quantity")
    with localcontext() as ctx:
        ctx.prec = 34
        return number * f1 / f2


def sha256_file(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def check_record(record):
    """Check explicit structured fields only; absence of errors is not PASS."""
    errors = []
    project = record.get("project_id")
    if not isinstance(project, str) or not project.strip():
        errors.append("PROJECT_MISSING")
    if record.get("existing_url") and record.get("proposed_url") != record["existing_url"]:
        plan = record.get("migration_plan") or {}
        if not all(plan.get(k) for k in ("reason", "redirect", "canonical", "sitemap", "internal_links")):
            errors.append("URL_MIGRATION_UNPLANNED")
    before = record.get("protected_facts_before", {})
    after = record.get("protected_facts_after", {})
    if before != after:
        errors.append("PROTECTED_FACT_CHANGED")
    images = record.get("images", [])
    expected = record.get("expected_image_count")
    ids = [i.get("image_id") for i in images]
    if type(expected) is not int or expected < 0 or len(images) != expected or any(not x for x in ids) or len(set(ids)) != len(ids):
        errors.append("IMAGE_MAPPING_INCOMPLETE")
    for image in images:
        alt = image.get("alt")
        if not isinstance(alt, str) or (not alt.strip() and (image.get("alt_status") != "INTENTIONALLY_EMPTY" or not image.get("alt_reason"))):
            errors.append("IMAGE_ALT_MISSING")
    for claim in record.get("claims", []):
        if claim.get("publishable_fact") and (claim.get("grade") not in ("A", "B") or not claim.get("source") or claim.get("conflict")):
            errors.append("UNSUPPORTED_FACT")
    for link in record.get("links", []):
        if link.get("publishable") and (link.get("verification_status") != "VERIFIED" or not link.get("target_url")):
            errors.append("UNVERIFIED_LINK")
    owners = {}
    for owner in record.get("owners", []):
        if owner.get("project_id") != project:
            errors.append("CROSS_PROJECT_RECORD")
            continue
        if owner.get("status") != "PUBLISHED":
            continue
        key = tuple(str(owner.get(k, "")).strip().casefold() for k in ("market", "language", "keyword", "intent"))
        url = owner.get("owner_url")
        if not all(key) or not url:
            errors.append("OWNERSHIP_INCOMPLETE")
            continue
        if key in owners and owners[key] != url:
            errors.append("PUBLISHED_OWNER_CONFLICT")
        owners[key] = url
    if record.get("editorial_decision") == "PASS":
        if record.get("language_status") != "EXECUTED" or record.get("independent_review_status") != "PASS":
            errors.append("FALSE_REVIEW_PASS")
        if record.get("critical_evidence_gap"):
            errors.append("CRITICAL_EVIDENCE_GAP")
    return sorted(set(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("convert")
    c.add_argument("value")
    c.add_argument("source", choices=UNITS)
    c.add_argument("target", choices=UNITS)
    h = sub.add_parser("hash")
    h.add_argument("path", type=Path)
    r = sub.add_parser("check")
    r.add_argument("path", type=Path)
    args = parser.parse_args()
    if args.command == "convert":
        print(convert(args.value, args.source, args.target))
    elif args.command == "hash":
        print(sha256_file(args.path))
    else:
        errors = check_record(json.loads(args.path.read_text(encoding="utf-8")))
        print(json.dumps({"structural_errors": errors, "scope": "structured fields only; not editorial approval"}, indent=2))
        return int(bool(errors))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
