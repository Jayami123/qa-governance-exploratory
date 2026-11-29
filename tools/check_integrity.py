#!/usr/bin/env python3
"""Integrity checker for the P7 governance repository (Phase 0, standard library only).

Checks, with the error code shown in brackets:

  [SRC]    governance/sources.json: schema, timezone, timeout-margin field, run and release inventory.
  [EMB]    governance/embargo-ids.json shape. Embargoed IDs appear only as an ID-and-status row
           in governed Markdown and never in a CSV ledger. "reported privately" is not allowed.
  [BOX]    every governed .md opens with the five-line summary box, in order, with valid values.
  [EVID]   every evidence item in a box, and every evidence_ref in tests.csv, resolves.
  [LINK]   every relative Markdown link in governed documents and README.md resolves.
  [COUNT]  every count marker <!-- count: <csv> <column>=<value> = N --> matches the CSV.
  [CSV]    products/*/risks.csv and tests.csv pass the schema in tools/build_matrix.py.
  [WF]     every workflow job declares timeout-minutes; every step has a timeout-minutes cap;
           job timeout minus the sum of step caps is at least 10; job timeout is at least the
           measured runtime in governance/sources.json plus 10; the runner is pinned (not
           *-latest); third-party actions are pinned by full SHA with a version comment;
           permissions are explicit and read or none; no secrets are referenced.

  [SUITE]  governance/sources.json suites: pins are full SHAs; suite run and release links resolve
           offline by format and membership against the inventory (no live HTTP).
  [GOV]    governance/scope.csv (27 rows + 1 held-private ID in scope.md = the 28 plan IDs),
           governance/rtm-spine.csv (15 RTM keys with actual state), governance/findings-index.json
           (canonical IDs, aliases, held headline wording). Embargo rules apply to governance CSV/JSON.

Warnings (do not fail the check): a job whose measured_runtime_minutes is null has not been
measured yet, so only the step-cap rule is enforced for it.

The workflow YAML is read by a small parser that supports the subset this repository uses:
block mappings, block sequences, plain and quoted scalars, integers and booleans, and
trailing comments. Flow collections and block scalars are rejected with an error.

Usage: python3 tools/check_integrity.py [--root DIR]
Exit status: 0 = pass, 1 = integrity failures, 2 = usage error.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

from build_matrix import REPO_ROOT, load_product  # noqa: E402

GOVERNED_DIRS = ("policy", "governance", "defects", "rca", "products")
BOX_LABELS = ("Decision", "Evidence", "Confidence", "Scope", "Last verified")
TIMEZONE = "Asia/Colombo"
MARGIN_MINUTES = 10
LAST_VERIFIED_RE = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2} Asia/Colombo$")
CONFIDENCE_RE = re.compile(r"^(High|Medium|Low)\b[\s,:;—-]+\S")
COUNT_RE = re.compile(r"<!--\s*count:\s*(\S+)\s+(\w[\w-]*)=(\S+?)\s*=\s*(\d+)\s*-->")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
FORBIDDEN_PHRASES = ("reported privately",)
REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*$")
EMBARGO_STATUSES = ("embargoed", "held-private", "deferred", "status-conflict")
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
SUITE_KEY_RE = re.compile(r"^[A-Za-z0-9_.-]+$")
EXPECTED_SCOPE_IDS = (
    "P7-CHARTER-001", "P7-CHARTER-002", "P7-CHARTER-003", "P7-CHARTER-004", "P7-CHARTER-005",
    "P7-CHARTER-006", "P7-CHARTER-007",
    "P7-DEF-001", "P7-DEF-002", "P7-DEF-003", "P7-DEF-004", "P7-DEF-005", "P7-DEF-006",
    "P7-TEAR-001", "P7-TEAR-002", "P7-TEAR-003", "P7-TEAR-004",
    "P7-GOV-001", "P7-GOV-002", "P7-GOV-003", "P7-GOV-004", "P7-GOV-005", "P7-GOV-006",
    "P7-GOV-007", "P7-GOV-008",
    "P7-RULE-001", "P7-RULE-002", "P7-RULE-003",
)
SCOPE_COLUMNS = ["id", "nov8_disposition", "phase1_disposition", "role", "target", "evidence_repo", "evidence_pointer", "note"]
NOV8_TOTALS = {"KEEP": 19, "ALIAS": 2, "DEFER": 6, "DROP": 1}
SCOPE_HELD = {"P7-DEF-006": "DEFER"}  # embargoed: ID and status only, so it is not a CSV row
PHASE1_DISPOSITIONS = ("KEEP", "ALIAS", "DEFER-HELD", "TOMBSTONE")
RTM_COLUMNS = ["rtm_key", "owning_pack", "planned_p5_cases", "actual_state", "evidence_repo", "evidence_pointer", "note"]
RTM_KEYS = (
    "R-CAL-BOOK-RACE", "R-CAL-OVERLAP", "R-CAL-TZ", "R-CAL-DAILY", "R-CAL-CSV",
    "R-DOC-UPLOAD", "R-DOC-SEAL", "R-DOC-WH", "R-DOC-RL",
    "R-MED-OVERSELL", "R-MED-STRIPE",
    "R-TW-LOSTUPD", "R-TW-SANDBOX", "R-TW-RLS", "R-TW-BRUTE",
)
P5_PLANNED_RTM = ("R-CAL-DAILY", "R-CAL-CSV", "R-MED-STRIPE", "R-TW-SANDBOX", "R-TW-RLS", "R-TW-BRUTE")
RTM_STATES = ("confirmed", "suspected", "verified-control", "gated", "not-built", "pointer-only", "no-evidence-located")
PERMITTED_HEADLINES = {
    "P5-CAL-TOK-001": "A confirmed concurrency defect in a password-reset token. Detail is held by the owner.",
    "P5-MED-AUTHZ-001": "an authorization finding on Medusa customer cart routes. Detail held.",
    "P5-TW-MASS-001": "a mass-assignment finding on Twenty. Detail held.",
}
PROOF_STATES = ("confirmed", "suspected", "verified-control", "gated", "not-built", "pointer-only")
OWN_OWNER = "Jayami123"
SUITE_RUN_RE = re.compile(r"https://github\.com/Jayami123/([A-Za-z0-9_.-]+)/actions/runs/(\d+)")
SUITE_RELEASE_RE = re.compile(r"https://github\.com/Jayami123/([A-Za-z0-9_.-]+)/releases/tag/([\w.-]+)")
PINNED_RUNNER_RE = re.compile(r"^(ubuntu|windows|macos)-\d{2}\.\d{2}$")
SHA_USES_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[\w./-]+)?@[0-9a-f]{40}$")
USES_LINE_RE = re.compile(r"^\s*(?:-\s+)?uses:\s*(\S+)(.*)$")
WORKFLOW_DIR = Path(".github") / "workflows"


# --------------------------------------------------------------------------- report


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, code: str, message: str) -> None:
        self.errors.append(f"[{code}] {message}")

    def warn(self, code: str, message: str) -> None:
        self.warnings.append(f"[{code}] {message}")


def is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def safe_join(root: Path, relative: str) -> Path | None:
    """Return root/relative if the path is relative and stays inside root; otherwise None."""
    if not relative or relative.startswith("/") or "\\" in relative or ".." in Path(relative).parts:
        return None
    return root / relative


# --------------------------------------------------------------------------- YAML subset


class YamlError(Exception):
    pass


def _strip_comment(line: str) -> str:
    quote: str | None = None
    for index, char in enumerate(line):
        if quote:
            if char == quote:
                quote = None
        elif char in "\"'":
            quote = char
        elif char == "#" and (index == 0 or line[index - 1] in " \t"):
            return line[:index].rstrip()
    return line.rstrip()


def _is_item(content: str) -> bool:
    return content == "-" or content.startswith("- ")


def _split_key(content: str) -> tuple[str, str] | None:
    match = re.match(r"^(\"[^\"]*\"|'[^']*'|[^\s'\"#][^:]*?)\s*:(?:\s+(.*))?$", content)
    if not match:
        return None
    return match.group(1).strip("\"'"), (match.group(2) or "")


def _scalar(text: str) -> object:
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    if text[:1] in "[{|>&*!%@`":
        raise YamlError(f"unsupported YAML construct: {text!r}")
    if re.fullmatch(r"-?\d+", text):
        return int(text)
    if text in ("true", "false"):
        return text == "true"
    if text in ("null", "~"):
        return None
    return text


def _node(lines: list[list], pos: int, indent: int) -> tuple[object, int]:
    _ind, content = lines[pos]
    if _is_item(content):
        return _list(lines, pos, indent)
    if _split_key(content) is not None:
        return _map(lines, pos, indent)
    return _scalar(content), pos + 1


def _map(lines: list[list], pos: int, indent: int) -> tuple[dict, int]:
    result: dict = {}
    while pos < len(lines):
        ind, content = lines[pos]
        if ind < indent:
            break
        if ind > indent:
            raise YamlError(f"unexpected indentation near {content!r}")
        if _is_item(content):
            break
        pair = _split_key(content)
        if pair is None:
            raise YamlError(f"expected 'key: value' near {content!r}")
        key, rest = pair
        if key in result:
            raise YamlError(f"duplicate key {key!r}")
        pos += 1
        if rest:
            result[key] = _scalar(rest)
        elif pos < len(lines) and (
            lines[pos][0] > indent or (lines[pos][0] == indent and _is_item(lines[pos][1]))
        ):
            result[key], pos = _node(lines, pos, lines[pos][0])
        else:
            result[key] = None
    return result, pos


def _list(lines: list[list], pos: int, indent: int) -> tuple[list, int]:
    items: list = []
    while pos < len(lines):
        ind, content = lines[pos]
        if ind != indent or not _is_item(content):
            break
        rest = content[1:].strip()
        if not rest:
            pos += 1
            if pos < len(lines) and lines[pos][0] > indent:
                value, pos = _node(lines, pos, lines[pos][0])
            else:
                value = None
            items.append(value)
        else:
            new_indent = indent + (len(content) - len(content[1:].lstrip()))
            lines[pos] = [new_indent, rest]
            value, pos = _node(lines, pos, new_indent)
            items.append(value)
    return items, pos


def parse_yaml(text: str) -> object:
    """Parse the YAML subset used by this repository's workflows."""
    lines: list[list] = []
    for raw in text.splitlines():
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise YamlError("tab indentation is not supported")
        stripped = _strip_comment(raw)
        if not stripped.strip():
            continue
        indent = len(stripped) - len(stripped.lstrip(" "))
        lines.append([indent, stripped.strip()])
    if not lines:
        return None
    value, pos = _node(lines, 0, lines[0][0])
    if pos != len(lines):
        raise YamlError(f"unparsed content near {lines[pos][1]!r}")
    return value


# --------------------------------------------------------------------------- sources and inventory


def default_sources() -> dict:
    return {"repository": "", "runs": [], "releases": [], "jobs": {}, "suites": {}}


def load_sources(root: Path, report: Report) -> dict:
    path = root / "governance" / "sources.json"
    if not path.is_file():
        report.error("SRC", "governance/sources.json is missing")
        return default_sources()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        report.error("SRC", f"governance/sources.json is not valid JSON: {exc}")
        return default_sources()
    if not isinstance(data, dict):
        report.error("SRC", "governance/sources.json must be a JSON object")
        return default_sources()

    repository = data.get("repository")
    if not isinstance(repository, str) or not REPO_SLUG_RE.match(repository):
        report.error("SRC", "repository must be owner/name")
        repository = ""
    if data.get("schema_version") != 1:
        report.error("SRC", "schema_version must be 1")
    if data.get("timezone") != TIMEZONE:
        report.error("SRC", f"timezone must be {TIMEZONE}")
    last_verified = data.get("last_verified")
    if not isinstance(last_verified, str) or not LAST_VERIFIED_RE.match(last_verified):
        report.error("SRC", "last_verified must read 'YYYY-MM-DD HH:MM Asia/Colombo'")
    if data.get("timeout_margin_minutes") != MARGIN_MINUTES:
        report.error("SRC", f"timeout_margin_minutes must be {MARGIN_MINUTES}")

    runs_raw = data.get("runs", [])
    runs: list[dict] = []
    if not isinstance(runs_raw, list):
        report.error("SRC", "runs must be a list")
        runs_raw = []
    seen_ids: set[int] = set()
    for run in runs_raw:
        if not isinstance(run, dict) or not is_int(run.get("id")):
            report.error("SRC", f"run entry needs an integer id: {run!r}")
            continue
        if run["id"] in seen_ids:
            report.error("SRC", f"run {run['id']} is listed twice")
        seen_ids.add(run["id"])
        if run.get("url") != f"https://github.com/{repository}/actions/runs/{run['id']}":
            report.error("SRC", f"run {run['id']} url must be its run link in {repository}")
        runs.append(run)

    releases = data.get("releases", [])
    if not isinstance(releases, list) or not all(isinstance(tag, str) for tag in releases):
        report.error("SRC", "releases must be a list of tag names")
        releases = []

    jobs_raw = data.get("jobs", {})
    jobs: dict[str, dict] = {}
    if not isinstance(jobs_raw, dict):
        report.error("SRC", "jobs must be an object")
        jobs_raw = {}
    for name, job in jobs_raw.items():
        if not isinstance(job, dict) or not isinstance(job.get("workflow"), str) or not isinstance(job.get("job"), str):
            report.error("SRC", f"job {name!r} needs workflow and job names")
            continue
        measured = job.get("measured_runtime_minutes")
        if measured is not None and (not is_int(measured) or measured < 0):
            report.error("SRC", f"job {name!r}: measured_runtime_minutes must be a whole number of minutes or null")
            continue
        jobs[name] = job

    suites = load_suites(data.get("suites", {}), report)
    return {"repository": repository, "runs": runs, "releases": list(releases), "jobs": jobs, "suites": suites}


def load_suites(raw: object, report: Report) -> dict[str, dict]:
    """Validate the sibling-suite inventory: pins, tags, releases and run IDs."""
    if not isinstance(raw, dict):
        report.error("SRC", "suites must be an object keyed by repository name")
        return {}
    suites: dict[str, dict] = {}
    for name, entry in raw.items():
        where = f"suite {name!r}"
        if not SUITE_KEY_RE.match(name) or not isinstance(entry, dict):
            report.error("SRC", f"{where}: needs a repository name and an object")
            continue
        if not isinstance(entry.get("main"), str) or not SHA_RE.match(entry["main"]):
            report.error("SRC", f"{where}: main must be a full 40-character commit SHA")
        tags = entry.get("tags", {})
        if not isinstance(tags, dict) or not all(isinstance(k, str) and isinstance(v, str) and SHA_RE.match(v) for k, v in tags.items()):
            report.error("SRC", f"{where}: tags must map tag names to full commit SHAs")
            tags = {}
        releases = entry.get("releases", [])
        if not isinstance(releases, list) or not all(isinstance(tag, str) for tag in releases):
            report.error("SRC", f"{where}: releases must be a list of tag names")
            releases = []
        runs = entry.get("runs", [])
        if not isinstance(runs, list) or not all(is_int(run) for run in runs) or len(set(runs)) != len(runs):
            report.error("SRC", f"{where}: runs must be a list of distinct integer run IDs")
            runs = []
        suites[name] = {"tags": tags, "releases": list(releases), "runs": set(runs)}
    return suites


def make_resolver(root: Path, sources: dict):
    """Return a function that resolves one evidence item to None (ok) or an error string."""
    repo = re.escape(sources["repository"])
    run_ids = {run["id"] for run in sources["runs"]}
    releases = set(sources["releases"])
    run_re = re.compile(rf"https://github\.com/{repo}/actions/runs/(\d+)")
    release_re = re.compile(rf"https://github\.com/{repo}/releases/tag/([\w.-]+)")

    def resolve(item: str) -> str | None:
        if not item:
            return "empty evidence item"
        match = run_re.fullmatch(item)
        if match:
            return None if int(match.group(1)) in run_ids else f"run {match.group(1)} is not in the runs inventory"
        match = release_re.fullmatch(item)
        if match:
            return None if match.group(1) in releases else f"release {match.group(1)} is not in the releases inventory"
        match = SUITE_RUN_RE.fullmatch(item)
        if match and match.group(1) in sources["suites"]:
            suite = sources["suites"][match.group(1)]
            if int(match.group(2)) in suite["runs"]:
                return None
            return f"run {match.group(2)} is not in the {match.group(1)} runs inventory"
        match = SUITE_RELEASE_RE.fullmatch(item)
        if match and match.group(1) in sources["suites"]:
            suite = sources["suites"][match.group(1)]
            if match.group(2) in suite["releases"]:
                return None
            return f"release {match.group(2)} is not in the {match.group(1)} releases inventory"
        if item.startswith(("http://", "https://")):
            return "only this repository's or an inventoried sibling suite's run and release links are accepted as evidence"
        match = re.fullmatch(r"ledger:([^#\s]+)#(\S+)", item)
        if match:
            return resolve_ledger(root, match.group(1), match.group(2))
        path = safe_join(root, item)
        if path is None:
            return "local path must be relative and stay inside the repository"
        return None if path.exists() else "local path does not exist"

    return resolve


def resolve_ledger(root: Path, relative: str, case_id: str) -> str | None:
    path = safe_join(root, relative)
    if path is None or not path.is_file():
        return f"ledger file {relative} does not exist"
    with path.open(encoding="utf-8-sig", newline="") as handle:
        ids = {(row.get("case_id") or "").strip() for row in csv.DictReader(handle)}
    return None if case_id in ids else f"case_id {case_id} is not in {relative}"


# --------------------------------------------------------------------------- embargo


def load_embargo(root: Path, report: Report) -> list[dict]:
    path = root / "governance" / "embargo-ids.json"
    if not path.is_file():
        report.error("EMB", "governance/embargo-ids.json is missing")
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        report.error("EMB", f"governance/embargo-ids.json is not valid JSON: {exc}")
        return []
    if not isinstance(data, dict) or set(data) - {"schema_version", "entries"}:
        report.error("EMB", "governance/embargo-ids.json may hold only schema_version and entries")
        return []
    entries = data.get("entries", [])
    if not isinstance(entries, list):
        report.error("EMB", "entries must be a list")
        return []
    valid: list[dict] = []
    seen: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"id", "status"}:
            report.error("EMB", f"each embargo entry holds only id and status: {entry!r}")
            continue
        if not isinstance(entry["id"], str) or not ID_RE.match(entry["id"]):
            report.error("EMB", f"embargo id {entry['id']!r} is not a valid ID")
            continue
        if entry["status"] not in EMBARGO_STATUSES:
            report.error("EMB", f"embargo {entry['id']} has status {entry['status']!r}; allowed: {', '.join(EMBARGO_STATUSES)}")
            continue
        if entry["id"] in seen:
            report.error("EMB", f"embargo id {entry['id']} is listed twice")
        seen.add(entry["id"])
        valid.append(entry)
    return valid


def check_embargo_text(text: str, rel: str, entries: list[dict], report: Report, is_csv: bool) -> None:
    for entry in entries:
        ident, status = entry["id"], entry["status"]
        mention = re.compile(r"(?<![A-Za-z0-9-])" + re.escape(ident) + r"(?![A-Za-z0-9-])")
        id_status_row = re.compile(r"\|\s*" + re.escape(ident) + r"\s*\|\s*" + re.escape(status) + r"\s*\|")
        for number, line in enumerate(text.splitlines(), 1):
            if not mention.search(line):
                continue
            if is_csv:
                report.error("EMB", f"{rel} line {number}: embargoed ID {ident} in a CSV ledger; CSV ledgers never carry embargoed rows")
            elif not id_status_row.fullmatch(line.strip()):
                report.error("EMB", f"{rel} line {number}: embargoed ID {ident} outside an ID-and-status row")


def check_forbidden_phrases(text: str, rel: str, report: Report) -> None:
    lowered = text.lower()
    for phrase in FORBIDDEN_PHRASES:
        if phrase in lowered:
            report.error("EMB", f"{rel}: the phrase {phrase!r} is not allowed in governed documents")


# --------------------------------------------------------------------------- documents


def check_box(text: str, rel: str, resolve, report: Report) -> None:
    lines = [line.rstrip() for line in text.lstrip("﻿").splitlines() if line.strip()]
    if len(lines) < 5:
        report.error("BOX", f"{rel}: the summary box needs five lines at the top of the file")
        return
    for label, line in zip(BOX_LABELS, lines[:5]):
        prefix = label + ":"
        if not line.startswith(prefix):
            report.error("BOX", f"{rel}: expected the '{label}:' line here, found {line[:50]!r}")
            return
        if not line[len(prefix):].strip():
            report.error("BOX", f"{rel}: the '{label}:' line is empty")
            return
    values = {label: line[len(label) + 1:].strip() for label, line in zip(BOX_LABELS, lines[:5])}
    for item in values["Evidence"].split(";"):
        problem = resolve(item.strip())
        if problem:
            report.error("EVID", f"{rel}: evidence {item.strip()!r}: {problem}")
    if not CONFIDENCE_RE.match(values["Confidence"]):
        report.error("BOX", f"{rel}: Confidence must start with High, Medium or Low and give a reason")
    if not LAST_VERIFIED_RE.match(values["Last verified"]):
        report.error("BOX", f"{rel}: Last verified must read 'YYYY-MM-DD HH:MM Asia/Colombo'")


def check_links(text: str, path: Path, root: Path, report: Report, rel: str) -> None:
    for match in LINK_RE.finditer(text):
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_path = target.split("#", 1)[0]
        if not target_path:
            continue
        resolved = path.parent / target_path
        if not resolved.exists():
            report.error("LINK", f"{rel}: link target {target!r} does not resolve")


def check_counts(text: str, root: Path, report: Report, rel: str) -> None:
    for match in COUNT_RE.finditer(text):
        csv_rel, column, value, claimed = match.groups()
        path = safe_join(root, csv_rel)
        if path is None or not path.is_file():
            report.error("COUNT", f"{rel}: count source {csv_rel} does not exist")
            continue
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if column not in (reader.fieldnames or []):
                report.error("COUNT", f"{rel}: count source {csv_rel} has no column {column}")
                continue
            actual = sum(1 for row in reader if (row.get(column) or "").strip() == value)
        if actual != int(claimed):
            report.error("COUNT", f"{rel}: claims {column}={value} is {claimed}, but {csv_rel} has {actual}")


def governed_docs(root: Path) -> list[Path]:
    docs: list[Path] = []
    for name in GOVERNED_DIRS:
        base = root / name
        if base.is_dir():
            docs.extend(sorted(path for path in base.rglob("*.md") if path.is_file()))
    return docs


# --------------------------------------------------------------------------- products


def check_products(root: Path, report: Report, resolve, entries: list[dict]) -> int:
    products = root / "products"
    checked = 0
    if products.is_dir():
        for directory in sorted(products.iterdir()):
            if not directory.is_dir():
                continue
            if not ((directory / "risks.csv").exists() or (directory / "tests.csv").exists()):
                continue
            checked += 1
            _risks, tests, problems = load_product(directory)
            for problem in problems:
                report.error("CSV", problem)
            for test in tests:
                reference = test.get("evidence_ref", "")
                if reference:
                    problem = resolve(reference)
                    if problem:
                        report.error("EVID", f"{directory.name}/tests.csv line {test['_line']}: evidence {reference!r}: {problem}")
        for csv_path in sorted(products.rglob("*.csv")):
            rel = csv_path.relative_to(root).as_posix()
            check_embargo_text(csv_path.read_text(encoding="utf-8-sig"), rel, entries, report, is_csv=True)
    return checked


# --------------------------------------------------------------------------- workflows


def check_permissions(permissions: object, where: str, report: Report) -> None:
    if not isinstance(permissions, dict) or not permissions:
        report.error("WF", f"{where}: declare explicit least-privilege permissions")
        return
    for scope, level in permissions.items():
        if level not in ("read", "none"):
            report.error("WF", f"{where}: permission {scope}={level} is not read or none")


def check_uses_comments(raw: str, rel: str, report: Report) -> None:
    for number, line in enumerate(raw.splitlines(), 1):
        match = USES_LINE_RE.match(line)
        if not match:
            continue
        reference, tail = match.group(1), match.group(2)
        if SHA_USES_RE.match(reference) and not re.match(r"^\s*#\s*v\d", tail):
            report.error("WF", f"{rel} line {number}: a SHA-pinned action needs a trailing version comment")


def check_job(rel: str, job_id: str, job: object, top_permissions: object, sources: dict, report: Report) -> None:
    where = f"{rel} job {job_id}"
    if not isinstance(job, dict):
        report.error("WF", f"{where}: must be a mapping")
        return
    timeout = job.get("timeout-minutes")
    if not is_int(timeout):
        report.error("WF", f"{where}: missing timeout-minutes")
        timeout = None
    runner = job.get("runs-on")
    if not isinstance(runner, str) or runner.endswith("-latest") or not PINNED_RUNNER_RE.match(runner):
        report.error("WF", f"{where}: runs-on must be a pinned image such as ubuntu-24.04, not {runner!r}")
    if "permissions" in job:
        check_permissions(job["permissions"], where, report)
    elif top_permissions is None:
        report.error("WF", f"{where}: declare permissions at job or workflow level")
    steps = job.get("steps")
    if not isinstance(steps, list) or not steps:
        report.error("WF", f"{where}: needs a non-empty steps list")
        return
    total = 0
    complete = True
    for index, step in enumerate(steps, 1):
        step_where = f"{where} step {index}"
        if not isinstance(step, dict):
            report.error("WF", f"{step_where}: must be a mapping")
            complete = False
            continue
        cap = step.get("timeout-minutes")
        if not is_int(cap):
            report.error("WF", f"{step_where}: has no timeout-minutes cap")
            complete = False
            continue
        total += cap
        uses = step.get("uses")
        if uses is not None and (not isinstance(uses, str) or not SHA_USES_RE.match(uses)):
            report.error("WF", f"{step_where}: uses must be pinned to a full 40-character commit SHA")
        if uses is None and not isinstance(step.get("run"), str):
            report.error("WF", f"{step_where}: needs either uses or run")
    if timeout is not None and complete:
        margin = timeout - total
        if margin < MARGIN_MINUTES:
            report.error(
                "WF",
                f"{where}: step caps sum to {total}; timeout {timeout} leaves a margin of {margin} (need {MARGIN_MINUTES})",
            )
    entry = next(
        (item for item in sources["jobs"].values() if item.get("workflow") == rel and item.get("job") == job_id),
        None,
    )
    if entry is None:
        report.error("WF", f"{where}: not recorded in governance/sources.json jobs")
        return
    measured = entry.get("measured_runtime_minutes")
    if measured is None:
        report.warn("WF", f"{where}: runtime not yet measured; margin over measured runtime not checked")
    elif timeout is not None and timeout < measured + MARGIN_MINUTES:
        report.error(
            "WF",
            f"{where}: timeout {timeout} is below measured runtime {measured} plus {MARGIN_MINUTES}",
        )


def check_workflows(root: Path, report: Report, sources: dict) -> tuple[int, set[tuple[str, str]]]:
    directory = root / WORKFLOW_DIR
    files = sorted([*directory.glob("*.yml"), *directory.glob("*.yaml")]) if directory.is_dir() else []
    declared: set[tuple[str, str]] = set()
    for path in files:
        rel = path.relative_to(root).as_posix()
        raw = path.read_text(encoding="utf-8")
        check_uses_comments(raw, rel, report)
        if "secrets." in raw:
            report.error("WF", f"{rel}: references secrets; P7 CI must not use secrets")
        try:
            document = parse_yaml(raw)
        except YamlError as exc:
            report.error("WF", f"{rel}: cannot be parsed by the checker: {exc}")
            continue
        if not isinstance(document, dict):
            report.error("WF", f"{rel}: must be a YAML mapping")
            continue
        top_permissions = document.get("permissions")
        if top_permissions is not None:
            check_permissions(top_permissions, f"{rel} top level", report)
        jobs = document.get("jobs")
        if not isinstance(jobs, dict) or not jobs:
            report.error("WF", f"{rel}: needs a jobs mapping")
            continue
        for job_id, job in jobs.items():
            declared.add((rel, job_id))
            check_job(rel, job_id, job, top_permissions, sources, report)
    for name, entry in sources["jobs"].items():
        if (entry.get("workflow"), entry.get("job")) not in declared:
            report.error(
                "WF",
                f"governance/sources.json job {name!r} points to {entry.get('workflow')} job {entry.get('job')}, which does not exist",
            )
    return len(files), declared


# --------------------------------------------------------------------------- governance ledgers


def _is_held_row(value: str) -> bool:
    return value in SCOPE_HELD


def _suite_or_local(repo: str, sources: dict) -> bool:
    return repo in ("this-repo", "plan-off-repo") or repo in sources["suites"]


def load_findings_index(root: Path, report: Report, entries: list[dict]) -> tuple[set[str], set[str]]:
    """Return (canonical IDs, alias IDs) from governance/findings-index.json."""
    path = root / "governance" / "findings-index.json"
    if not path.is_file():
        return set(), set()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        report.error("GOV", f"governance/findings-index.json is not valid JSON: {exc}")
        return set(), set()
    if not isinstance(data, dict) or set(data) != {"schema_version", "note", "canonical"}:
        report.error("GOV", "findings-index.json may hold only schema_version, note and canonical")
        return set(), set()
    canonical = data["canonical"]
    if not isinstance(canonical, list):
        report.error("GOV", "findings-index.json: canonical must be a list")
        return set(), set()
    ids: set[str] = set()
    aliases: set[str] = set()
    for item in canonical:
        if not isinstance(item, dict):
            report.error("GOV", f"findings-index.json: each canonical entry is an object: {item!r}")
            continue
        ident = item.get("id")
        if not isinstance(ident, str) or not ID_RE.match(ident):
            report.error("GOV", f"findings-index.json: invalid id {ident!r}")
            continue
        if ident in ids:
            report.error("GOV", f"findings-index.json: {ident} is listed twice")
        ids.add(ident)
        if item.get("proof_state") not in PROOF_STATES:
            report.error("GOV", f"findings-index.json: {ident} proof_state must be one of {', '.join(PROOF_STATES)}")
        disclosure = item.get("disclosure_state")
        if disclosure not in ("public", "headline-only"):
            report.error("GOV", f"findings-index.json: {ident} disclosure_state must be public or headline-only")
        if disclosure == "headline-only":
            if ident not in PERMITTED_HEADLINES or item.get("headline") != PERMITTED_HEADLINES[ident]:
                report.error("GOV", f"findings-index.json: {ident} headline is not the permitted wording")
            if "title" in item:
                report.error("GOV", f"findings-index.json: headline-only {ident} must not carry a title")
        for alias in item.get("aliases", []):
            if not isinstance(alias, str) or not ID_RE.match(alias):
                report.error("GOV", f"findings-index.json: {ident} has an invalid alias {alias!r}")
            elif alias in aliases or alias == ident:
                report.error("GOV", f"findings-index.json: alias {alias} is listed twice or equals its canonical ID")
            aliases.add(alias)
    for ident in PERMITTED_HEADLINES:
        if ident not in ids:
            report.error("GOV", f"findings-index.json: permitted headline item {ident} is missing")
    if ids & aliases:
        report.error("GOV", f"findings-index.json: an ID is both canonical and an alias: {sorted(ids & aliases)}")
    return ids, aliases


def check_scope(root: Path, report: Report, resolve, sources: dict, entries: list[dict], canonical: set[str]) -> None:
    path = root / "governance" / "scope.csv"
    if not path.is_file():
        return
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != SCOPE_COLUMNS:
            report.error("GOV", f"governance/scope.csv: header must be {','.join(SCOPE_COLUMNS)}")
            return
        rows = list(reader)
    ids = [(row["id"] or "").strip() for row in rows]
    if len(set(ids)) != len(ids):
        report.error("GOV", "governance/scope.csv: an ID is listed twice")
    held = {entry["id"] for entry in entries}
    for ident in ids:
        if ident not in EXPECTED_SCOPE_IDS:
            report.error("GOV", f"governance/scope.csv: {ident!r} is not one of the 28 plan IDs")
    for ident in EXPECTED_SCOPE_IDS:
        if ident not in ids and not (_is_held_row(ident) and ident in held):
            report.error("GOV", f"scope ID {ident} is neither in scope.csv nor a held embargo row")
    counts = {key: 0 for key in NOV8_TOTALS}
    for row in rows:
        ident = (row["id"] or "").strip()
        where = f"governance/scope.csv {ident}"
        nov8, phase1, role = row["nov8_disposition"], row["phase1_disposition"], row["role"]
        if nov8 not in NOV8_TOTALS:
            report.error("GOV", f"{where}: nov8_disposition {nov8!r} is not valid")
        else:
            counts[nov8] += 1
        if role == "alias":
            if phase1 != "ALIAS" or row["target"] not in canonical:
                report.error("GOV", f"{where}: an alias needs phase1 ALIAS and a canonical target in findings-index.json")
        elif role == "tombstone":
            if phase1 != "TOMBSTONE" or row["target"] != "-":
                report.error("GOV", f"{where}: a tombstone needs phase1 TOMBSTONE and no target")
        elif role == "canonical":
            if phase1 != "KEEP" or row["target"] != "-":
                report.error("GOV", f"{where}: a canonical row needs phase1 KEEP and no target")
        else:
            report.error("GOV", f"{where}: role must be canonical, alias or tombstone")
        if phase1 not in PHASE1_DISPOSITIONS:
            report.error("GOV", f"{where}: phase1_disposition {phase1!r} is not valid")
        if not _suite_or_local(row["evidence_repo"], sources):
            report.error("GOV", f"{where}: evidence_repo {row['evidence_repo']!r} is not a suite key, this-repo or plan-off-repo")
        if row["evidence_repo"] == "this-repo" and resolve(row["evidence_pointer"]) is not None:
            report.error("GOV", f"{where}: local evidence_pointer {row['evidence_pointer']!r} does not resolve")
        if not row["evidence_pointer"] or not row["note"]:
            report.error("GOV", f"{where}: evidence_pointer and note are required")
    expected_csv = {key: NOV8_TOTALS[key] - sum(1 for v in SCOPE_HELD.values() if v == key) for key in NOV8_TOTALS}
    if counts != expected_csv:
        report.error("GOV", f"governance/scope.csv: nov8 counts are {counts}; the plan has {expected_csv} in this file plus the held row")


def check_rtm(root: Path, report: Report, resolve, sources: dict) -> None:
    path = root / "governance" / "rtm-spine.csv"
    if not path.is_file():
        return
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != RTM_COLUMNS:
            report.error("GOV", f"governance/rtm-spine.csv: header must be {','.join(RTM_COLUMNS)}")
            return
        rows = list(reader)
    keys = [(row["rtm_key"] or "").strip() for row in rows]
    if sorted(keys) != sorted(RTM_KEYS):
        report.error("GOV", "governance/rtm-spine.csv: must hold exactly the 15 RTM keys, once each")
    for row in rows:
        key = (row["rtm_key"] or "").strip()
        where = f"governance/rtm-spine.csv {key}"
        state = row["actual_state"]
        if state not in RTM_STATES:
            report.error("GOV", f"{where}: actual_state {state!r} is not in the vocabulary")
        if key in P5_PLANNED_RTM and state in ("", "planned"):
            report.error("GOV", f"{where}: a P5-planned edge needs its actual ledger state, not a plan")
        if not _suite_or_local(row["evidence_repo"], sources):
            report.error("GOV", f"{where}: evidence_repo {row['evidence_repo']!r} is not valid")
        if row["evidence_repo"] == "this-repo" and resolve(row["evidence_pointer"]) is not None:
            report.error("GOV", f"{where}: local evidence_pointer does not resolve")
        if not row["note"] or not row["evidence_pointer"]:
            report.error("GOV", f"{where}: evidence_pointer and note are required")


def check_governance_text(root: Path, report: Report, entries: list[dict]) -> None:
    """Embargoed IDs never appear in governance CSV or JSON, except in the embargo register itself."""
    base = root / "governance"
    if not base.is_dir():
        return
    for path in sorted([*base.glob("*.csv"), *base.glob("*.json")]):
        if path.name == "embargo-ids.json":
            continue
        rel = path.relative_to(root).as_posix()
        check_embargo_text(path.read_text(encoding="utf-8-sig"), rel, entries, report, is_csv=True)


# --------------------------------------------------------------------------- driver


def run_checks(root: Path) -> tuple[Report, dict]:
    report = Report()
    sources = load_sources(root, report)
    entries = load_embargo(root, report)
    resolve = make_resolver(root, sources)

    documents = governed_docs(root)
    for path in documents:
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        check_box(text, rel, resolve, report)
        check_links(text, path, root, report, rel)
        check_counts(text, root, report, rel)
        check_embargo_text(text, rel, entries, report, is_csv=False)
        check_forbidden_phrases(text, rel, report)

    readme = root / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        check_links(text, readme, root, report, "README.md")
        check_counts(text, root, report, "README.md")
        check_embargo_text(text, "README.md", entries, report, is_csv=False)

    product_count = check_products(root, report, resolve, entries)
    canonical_ids, _alias_ids = load_findings_index(root, report, entries)
    check_scope(root, report, resolve, sources, entries, canonical_ids)
    check_rtm(root, report, resolve, sources)
    check_governance_text(root, report, entries)
    workflow_count, _declared = check_workflows(root, report, sources)
    stats = {
        "governed_documents": len(documents),
        "products": product_count,
        "workflows": workflow_count,
        "embargo_entries": len(entries),
    }
    return report, stats


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check summary boxes, links, counts, embargo, products and CI budgets.")
    parser.add_argument("--root", default=str(REPO_ROOT), help="repository root (default: this repo)")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"check_integrity: not a directory: {root}", file=sys.stderr)
        return 2

    report, stats = run_checks(root)
    for warning in report.warnings:
        print(f"WARN {warning}")
    if report.errors:
        for error in report.errors:
            print(f"FAIL {error}")
        print(f"integrity: FAILED with {len(report.errors)} error(s)")
        return 1
    summary = ", ".join(f"{key}={value}" for key, value in stats.items())
    print(f"integrity: PASSED ({summary}; warnings={len(report.warnings)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
