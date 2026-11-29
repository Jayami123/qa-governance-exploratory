#!/usr/bin/env python3
"""Coverage-matrix generator for the P7 governance repository (Phase 0, standard library only).

For each products/<product>/ that holds risks.csv and tests.csv, the tool validates
both CSVs and writes products/<product>/coverage-matrix.md. The Markdown is generated:
never edit it by hand. ``--check`` writes nothing and fails on a missing or stale file.

Exit status: 0 = ok, 1 = a generated file is missing or stale, 2 = invalid input.

Schema
------
risks.csv columns, in this order:
    risk_id, risk, context, impact_rationale, likelihood_evidence, confidence,
    mitigation, residual_decision, owner_role, review_trigger
  * risk_id must be a valid ID: FIX-... (fixtures only) or a plan ID such as
    R-CAL-BOOK-RACE or P5-TW-RLS-002 (see valid_id).
  * impact_rationale and likelihood_evidence are anchored prose. A bare score
    such as "3" or "4/5" is rejected: no unexplained 1-5 scores.
  * confidence is High, Medium or Low.

tests.csv columns, in this order:
    case_id, subcase_id, risk_id, suite, evidence_ref,
    implementation_status, outcome, residual_gap
  * case_id must be a valid ID (see valid_id). subcase_id is required ("-" if there is none).
  * risk_id must exist in the same product's risks.csv.
  * outcome is one of covered, partial, uncovered, gated, named-skip. Each outcome is
    reported as its own count. No blended percentage is produced anywhere.
  * implementation_status is one of planned, source-present, execution-evidence,
    gated, named-skip, deferred, retired. A plan is never shown as a run.
  * covered needs implementation_status=execution-evidence and a non-empty evidence_ref.
  * gated needs implementation_status=gated. named-skip needs implementation_status=named-skip.
  * every row that is not covered needs a residual_gap.
  * a (case_id, subcase_id) pair may appear only once per product.

evidence_ref is resolved by tools/check_integrity.py (run link, release link,
ledger row or local path). This tool only checks that it is present when required.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

RISK_COLUMNS = [
    "risk_id",
    "risk",
    "context",
    "impact_rationale",
    "likelihood_evidence",
    "confidence",
    "mitigation",
    "residual_decision",
    "owner_role",
    "review_trigger",
]
TEST_COLUMNS = [
    "case_id",
    "subcase_id",
    "risk_id",
    "suite",
    "evidence_ref",
    "implementation_status",
    "outcome",
    "residual_gap",
]
OUTCOMES = ("covered", "partial", "uncovered", "gated", "named-skip")
STATUSES = (
    "planned",
    "source-present",
    "execution-evidence",
    "gated",
    "named-skip",
    "deferred",
    "retired",
)
CONFIDENCE = ("High", "Medium", "Low")
FIX_ID_RE = re.compile(r"^FIX-[A-Z0-9]+(?:-[A-Z0-9]+)*$")
# Plan IDs: a prefix, then at least one segment that starts with a letter; later segments may
# start with a digit (P5-CAL-WH-002, P5-CAL-2FA-001, P7-CHARTER-001, R-CAL-BOOK-RACE, PB-DOC-001).
# A numeric-only tail is refused, so P1-001 is not a valid ID.
PLAN_ID_RE = re.compile(r"^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*$")
SCORE_RE = re.compile(r"^\s*[1-5]\s*(?:/\s*5)?\s*$")


def valid_id(value: str) -> bool:
    """True for a fixture ID (FIX-...) or a plan ID (see PLAN_ID_RE)."""
    return bool(FIX_ID_RE.match(value) or PLAN_ID_RE.match(value))


def read_csv_rows(path: Path, columns: list[str], shown: str, problems: list[str]) -> list[dict]:
    """Return the data rows of a CSV with the exact header, or [] and record problems."""
    if not path.is_file():
        problems.append(f"{shown}: file is missing")
        return []
    rows: list[dict] = []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != columns:
            problems.append(f"{shown}: header must be {','.join(columns)}")
            return []
        for row in reader:
            line = reader.line_num
            if None in row or any(value is None for value in row.values()):
                problems.append(f"{shown} line {line}: wrong number of fields")
                continue
            clean = {key: value.strip() for key, value in row.items()}
            clean["_line"] = line
            rows.append(clean)
    return rows


def validate_risks(rows: list[dict], shown: str, problems: list[str]) -> set[str]:
    """Check risks.csv rows and return the set of valid risk IDs."""
    ids: set[str] = set()
    for row in rows:
        where = f"{shown} line {row['_line']}"
        risk_id = row["risk_id"]
        if not valid_id(risk_id):
            problems.append(f"{where}: risk_id {risk_id!r} is not a valid ID (FIX-... or a plan ID such as P5-CAL-WH-002)")
        elif risk_id in ids:
            problems.append(f"{where}: duplicate risk_id {risk_id}")
        ids.add(risk_id)
        for column in RISK_COLUMNS:
            if not row[column]:
                problems.append(f"{where}: {column} is empty")
        for column in ("impact_rationale", "likelihood_evidence"):
            if row[column] and SCORE_RE.match(row[column]):
                problems.append(f"{where}: {column} is a bare score; anchor it in prose")
        if row["confidence"] and row["confidence"] not in CONFIDENCE:
            problems.append(f"{where}: confidence must be High, Medium or Low")
    return ids


def validate_tests(rows: list[dict], risk_ids: set[str], shown: str, problems: list[str]) -> None:
    """Check tests.csv rows against the schema and the outcome rules."""
    seen: set[tuple[str, str]] = set()
    for row in rows:
        where = f"{shown} line {row['_line']}"
        case_id, subcase_id = row["case_id"], row["subcase_id"]
        if not valid_id(case_id):
            problems.append(f"{where}: case_id {case_id!r} is not a valid ID (FIX-... or a plan ID such as P5-CAL-WH-002)")
        if not subcase_id:
            problems.append(f"{where}: subcase_id is empty (use '-' if there is none)")
        if (case_id, subcase_id) in seen:
            problems.append(f"{where}: duplicate case and subcase {case_id}/{subcase_id}")
        seen.add((case_id, subcase_id))
        if row["risk_id"] not in risk_ids:
            problems.append(f"{where}: risk_id {row['risk_id']!r} is not in risks.csv")
        if not row["suite"]:
            problems.append(f"{where}: suite is empty")
        status, outcome = row["implementation_status"], row["outcome"]
        if status not in STATUSES:
            problems.append(f"{where}: implementation_status {status!r} is not in the vocabulary")
        if outcome not in OUTCOMES:
            problems.append(f"{where}: outcome {outcome!r} is not in the vocabulary")
        if outcome == "covered":
            if status != "execution-evidence":
                problems.append(f"{where}: covered needs implementation_status=execution-evidence")
            if not row["evidence_ref"]:
                problems.append(f"{where}: covered needs a non-empty evidence_ref")
        if outcome == "gated" and status != "gated":
            problems.append(f"{where}: gated needs implementation_status=gated")
        if outcome == "named-skip" and status != "named-skip":
            problems.append(f"{where}: named-skip needs implementation_status=named-skip")
        if outcome and outcome != "covered" and not row["residual_gap"]:
            problems.append(f"{where}: a row that is not covered needs a residual_gap")


def load_product(product_dir: Path) -> tuple[list[dict], list[dict], list[str]]:
    """Read and validate one product. Returns (risks, tests, problems)."""
    problems: list[str] = []
    risks_shown = f"{product_dir.name}/risks.csv"
    tests_shown = f"{product_dir.name}/tests.csv"
    risks = read_csv_rows(product_dir / "risks.csv", RISK_COLUMNS, risks_shown, problems)
    tests = read_csv_rows(product_dir / "tests.csv", TEST_COLUMNS, tests_shown, problems)
    risk_ids = validate_risks(risks, risks_shown, problems)
    validate_tests(tests, risk_ids, tests_shown, problems)
    return risks, tests, problems


def _cell(value: str) -> str:
    return value.replace("|", "\\|")


def render(product: str, tests: list[dict], last_verified: str) -> str:
    """Render the generated coverage matrix, opening with the summary box."""
    prefix = f"products/{product}"
    outcome_counts = {outcome: 0 for outcome in OUTCOMES}
    status_counts = {status: 0 for status in STATUSES}
    for test in tests:
        outcome_counts[test["outcome"]] += 1
        status_counts[test["implementation_status"]] += 1

    lines = [
        f"Decision: Counts for product {product} are generated from its two CSVs; this document makes no readiness call.",
        f"Evidence: {prefix}/risks.csv; {prefix}/tests.csv",
        "Confidence: High - generated mechanically from the two source CSVs; each row carries its own evidence_ref and residual_gap.",
        f"Scope: product {product}; only the rows present in tests.csv; no version pin is recorded for this product.",
        f"Last verified: {last_verified}",
        "",
        f"# Coverage matrix: {product}",
        "",
        "This file is generated by `tools/build_matrix.py`. Do not edit it by hand; CI regenerates it and fails on any diff.",
        "",
        "## Counts",
        "",
        "Each outcome is its own denominator. No blended percentage is shown.",
        "",
        "| Outcome | Rows |",
        "| --- | ---: |",
    ]
    lines += [f"| {outcome} | {outcome_counts[outcome]} |" for outcome in OUTCOMES]
    lines += [
        f"| all rows | {len(tests)} |",
        "",
        "## Implementation status",
        "",
        "| Status | Rows |",
        "| --- | ---: |",
    ]
    lines += [f"| {status} | {status_counts[status]} |" for status in STATUSES]
    lines += ["", "## Matrix", ""]
    if not tests:
        lines.append("_No rows._")
    else:
        columns = [
            "risk_id",
            "case_id",
            "subcase_id",
            "suite",
            "evidence_ref",
            "implementation_status",
            "outcome",
            "residual_gap",
        ]
        lines.append("| " + " | ".join(columns) + " |")
        lines.append("| " + " | ".join("---" for _ in columns) + " |")
        for test in tests:
            lines.append("| " + " | ".join(_cell(test[column]) for column in columns) + " |")
    return "\n".join(lines) + "\n"


def read_last_verified(root: Path) -> tuple[str | None, str | None]:
    """Return (last_verified, error) from governance/sources.json."""
    path = root / "governance" / "sources.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return None, f"governance/sources.json cannot be read: {exc}"
    value = data.get("last_verified") if isinstance(data, dict) else None
    if not isinstance(value, str) or not value:
        return None, "governance/sources.json has no last_verified value"
    return value, None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate coverage-matrix.md per product.")
    parser.add_argument("--root", default=str(REPO_ROOT), help="repository root (default: this repo)")
    parser.add_argument(
        "--check",
        action="store_true",
        help="write nothing; fail if a generated matrix is missing or differs from the CSVs",
    )
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()

    last_verified, error = read_last_verified(root)
    if error:
        print(f"build_matrix: {error}", file=sys.stderr)
        return 2

    product_dirs = [
        directory
        for directory in sorted((root / "products").glob("*"))
        if directory.is_dir() and ((directory / "risks.csv").exists() or (directory / "tests.csv").exists())
    ]
    if not product_dirs:
        print("build_matrix: no products with risks.csv or tests.csv; nothing to generate")
        return 0

    invalid: list[str] = []
    stale: list[str] = []
    for directory in product_dirs:
        _risks, tests, problems = load_product(directory)
        if problems:
            invalid.extend(problems)
            continue
        text = render(directory.name, tests, last_verified)
        output = directory / "coverage-matrix.md"
        shown = output.relative_to(root).as_posix()
        if args.check:
            current = output.read_text(encoding="utf-8").replace("\r\n", "\n") if output.exists() else None
            if current != text:
                stale.append(shown)
        else:
            output.write_text(text, encoding="utf-8", newline="\n")
            print(f"build_matrix: wrote {shown}")

    if invalid:
        for problem in invalid:
            print(f"build_matrix: invalid: {problem}", file=sys.stderr)
        return 2
    if stale:
        for shown in stale:
            print(f"build_matrix: missing or stale (run tools/build_matrix.py): {shown}", file=sys.stderr)
        return 1
    if args.check:
        print(f"build_matrix: {len(product_dirs)} generated matrix file(s) are up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
