"""Unit tests for tools/check_integrity.py.

Each negative test copies the synthetic good fixture into a temporary repository, seeds one
defect and asserts that the checker rejects it with the expected error code.
"""

from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR.parent / "tools"))

import check_integrity as ci  # noqa: E402

FIXTURE = TESTS_DIR / "fixtures" / "good-repo"
REPORT = "governance/fixture-report.md"
WORKFLOW = ".github/workflows/governance.yml"
SHA = "11bd71901bbe5b1630ceea73d27597364c9af683"


class FixtureTestBase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "repo"
        shutil.copytree(FIXTURE, self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def edit(self, rel: str, old: str, new: str) -> None:
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text, f"fixture edit target missing in {rel}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")

    def remove_line_containing(self, rel: str, needle: str) -> None:
        path = self.root / rel
        kept = [line for line in path.read_text(encoding="utf-8").splitlines(keepends=True) if needle not in line]
        self.assertNotEqual(len(kept), len(path.read_text(encoding="utf-8").splitlines()), "no line removed")
        path.write_text("".join(kept), encoding="utf-8", newline="\n")

    def set_sources(self, mutate) -> None:
        path = self.root / "governance" / "sources.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        mutate(data)
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")

    def checks(self) -> list[str]:
        report, _stats = ci.run_checks(self.root)
        return report.errors

    def assertFailsWith(self, code: str, fragment: str = "") -> None:
        errors = self.checks()
        matching = [e for e in errors if e.startswith(f"[{code}]") and fragment in e]
        self.assertTrue(matching, f"expected [{code}] {fragment!r}; got {errors}")

    def run_cli(self) -> int:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            return ci.main(["--root", str(self.root)])


class GoodFixtureTests(FixtureTestBase):
    def test_good_fixture_passes_with_no_errors(self) -> None:
        self.assertEqual(self.checks(), [])

    def test_good_fixture_passes_through_the_cli(self) -> None:
        self.assertEqual(self.run_cli(), 0)


class SeededNegativeTests(FixtureTestBase):
    """The four negative cases the plan requires, each of which must fail as designed."""

    def test_seeded_broken_link_fails(self) -> None:
        self.edit(REPORT, "[risk file](../products/fixture/risks.csv)", "[risk file](../products/fixture/gone.csv)")
        self.assertFailsWith("LINK", "does not resolve")

    def test_seeded_broken_evidence_path_fails(self) -> None:
        self.edit(REPORT, "Evidence: products/fixture/tests.csv;", "Evidence: products/fixture/missing.csv;")
        self.assertFailsWith("EVID", "local path does not exist")

    def test_seeded_wrong_count_fails(self) -> None:
        self.edit(REPORT, "outcome=covered = 1", "outcome=covered = 2")
        self.assertFailsWith("COUNT", "claims outcome=covered is 2, but products/fixture/tests.csv has 1")

    def test_seeded_missing_box_line_fails(self) -> None:
        self.remove_line_containing(REPORT, "Scope:")
        self.assertFailsWith("BOX", "expected the 'Scope:' line")

    def test_seeded_expanded_embargo_row_fails(self) -> None:
        self.edit(REPORT, "| FIX-EMB-001 | embargoed |", "| FIX-EMB-001 | embargoed | Synthetic title |")
        self.assertFailsWith("EMB", "outside an ID-and-status row")


class BoxTests(FixtureTestBase):
    def test_box_must_come_first(self) -> None:
        path = self.root / REPORT
        path.write_text("# Heading first\n\n" + path.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        self.assertFailsWith("BOX", "expected the 'Decision:' line")

    def test_empty_label_fails(self) -> None:
        self.edit(REPORT, "Scope: fixture repository only; no product, no suite, no version pin.", "Scope:")
        self.assertFailsWith("BOX", "'Scope:' line is empty")

    def test_confidence_without_level_fails(self) -> None:
        self.edit(REPORT, "Confidence: High - the fixture", "Confidence: certain - the fixture")
        self.assertFailsWith("BOX", "Confidence must start with High, Medium or Low")

    def test_last_verified_without_timezone_fails(self) -> None:
        self.edit(REPORT, "Last verified: 2026-11-29 11:40 Asia/Colombo", "Last verified: 2026-11-29")
        self.assertFailsWith("BOX", "Last verified must read")

    def test_too_few_lines_fails(self) -> None:
        (self.root / REPORT).write_text("Decision: only one line\n", encoding="utf-8", newline="\n")
        self.assertFailsWith("BOX", "needs five lines")


class EvidenceAndInventoryTests(FixtureTestBase):
    def test_unknown_run_id_fails(self) -> None:
        self.edit(REPORT, "runs/1234567; ledger", "runs/7654321; ledger")
        self.assertFailsWith("EVID", "run 7654321 is not in the runs inventory")

    def test_external_link_is_not_accepted_as_evidence(self) -> None:
        self.edit(REPORT, "Evidence: products/fixture/tests.csv;", "Evidence: https://example.com/report;")
        self.assertFailsWith("EVID", "only this repository's or an inventoried sibling suite's run and release links")

    def test_ledger_id_must_exist(self) -> None:
        self.edit(REPORT, "ledger:products/fixture/tests.csv#FIX-001", "ledger:products/fixture/tests.csv#FIX-099")
        self.assertFailsWith("EVID", "case_id FIX-099 is not in")

    def test_csv_evidence_ref_must_resolve(self) -> None:
        self.edit("products/fixture/tests.csv", "https://github.com/Jayami123/qa-governance-exploratory/actions/runs/1234567", "https://github.com/Jayami123/qa-governance-exploratory/actions/runs/7654321")
        self.assertFailsWith("EVID", "run 7654321 is not in the runs inventory")

    def test_sources_run_url_must_match_its_id(self) -> None:
        self.set_sources(lambda d: d["runs"][0].update({"url": "https://github.com/Jayami123/qa-governance-exploratory/actions/runs/1"}))
        self.assertFailsWith("SRC", "url must be its run link")

    def test_wrong_timezone_fails(self) -> None:
        self.set_sources(lambda d: d.update({"timezone": "UTC"}))
        self.assertFailsWith("SRC", "timezone must be Asia/Colombo")

    def test_missing_sources_fails(self) -> None:
        (self.root / "governance" / "sources.json").unlink()
        self.assertFailsWith("SRC", "missing")


class EmbargoTests(FixtureTestBase):
    def test_embargoed_id_in_prose_fails(self) -> None:
        path = self.root / REPORT
        path.write_text(path.read_text(encoding="utf-8") + "\nSee FIX-EMB-001 for context.\n", encoding="utf-8", newline="\n")
        self.assertFailsWith("EMB", "outside an ID-and-status row")

    def test_embargoed_id_in_csv_ledger_fails(self) -> None:
        self.edit("products/fixture/tests.csv", "FIX-005,a,FIX-R-002", "FIX-EMB-001,a,FIX-R-002")
        self.assertFailsWith("EMB", "CSV ledgers never carry embargoed rows")

    def test_forbidden_phrase_fails(self) -> None:
        self.edit(REPORT, "Scope: fixture repository only", "Scope: reported privately to the vendor; fixture repository only")
        self.assertFailsWith("EMB", "'reported privately' is not allowed")

    def test_embargo_entry_may_hold_only_id_and_status(self) -> None:
        path = self.root / "governance" / "embargo-ids.json"
        path.write_text(json.dumps({"schema_version": 1, "entries": [{"id": "FIX-EMB-001", "status": "embargoed", "title": "x"}]}), encoding="utf-8")
        self.assertFailsWith("EMB", "each embargo entry holds only id and status")

    def test_embargo_status_other_than_embargoed_fails(self) -> None:
        path = self.root / "governance" / "embargo-ids.json"
        path.write_text(json.dumps({"schema_version": 1, "entries": [{"id": "FIX-EMB-001", "status": "public"}]}), encoding="utf-8")
        self.assertFailsWith("EMB", "allowed: embargoed, held-private, deferred, status-conflict")


class WorkflowBudgetTests(FixtureTestBase):
    def test_step_cap_margin_below_ten_fails(self) -> None:
        self.edit(WORKFLOW, "timeout-minutes: 20", "timeout-minutes: 12")
        self.assertFailsWith("WF", "leaves a margin of 4 (need 10)")

    def test_job_timeout_below_measured_runtime_plus_margin_fails(self) -> None:
        self.set_sources(lambda d: d["jobs"]["governance"].update({"measured_runtime_minutes": 15}))
        self.assertFailsWith("WF", "is below measured runtime 15 plus 10")

    def test_measured_runtime_with_exact_margin_passes(self) -> None:
        self.set_sources(lambda d: d["jobs"]["governance"].update({"measured_runtime_minutes": 10}))
        self.assertEqual(self.checks(), [])

    def test_unmeasured_job_is_a_warning_not_a_failure(self) -> None:
        self.set_sources(lambda d: d["jobs"]["governance"].update({"measured_runtime_minutes": None}))
        report, _stats = ci.run_checks(self.root)
        self.assertEqual(report.errors, [])
        self.assertTrue(any("not yet measured" in w for w in report.warnings))

    def test_missing_step_cap_fails(self) -> None:
        self.remove_line_containing(WORKFLOW, "timeout-minutes: 3")
        self.assertFailsWith("WF", "has no timeout-minutes cap")

    def test_latest_runner_fails(self) -> None:
        self.edit(WORKFLOW, "runs-on: ubuntu-24.04", "runs-on: ubuntu-latest")
        self.assertFailsWith("WF", "not 'ubuntu-latest'")

    def test_unpinned_action_fails(self) -> None:
        self.edit(WORKFLOW, f"actions/checkout@{SHA} # v4.2.2", "actions/checkout@v4")
        self.assertFailsWith("WF", "uses must be pinned to a full 40-character commit SHA")

    def test_missing_version_comment_fails(self) -> None:
        self.edit(WORKFLOW, f"actions/checkout@{SHA} # v4.2.2", f"actions/checkout@{SHA}")
        self.assertFailsWith("WF", "trailing version comment")

    def test_secret_reference_fails(self) -> None:
        self.edit(WORKFLOW, "run: python3 tools/check_integrity.py --root .", "run: echo ${{ secrets.TOKEN }} && python3 tools/check_integrity.py --root .")
        self.assertFailsWith("WF", "must not use secrets")

    def test_write_permission_fails(self) -> None:
        self.edit(WORKFLOW, "permissions:\n      contents: read", "permissions:\n      contents: write")
        self.assertFailsWith("WF", "contents=write is not read or none")

    def test_undeclared_job_fails(self) -> None:
        self.set_sources(lambda d: d["jobs"].pop("governance"))
        self.assertFailsWith("WF", "not recorded in governance/sources.json")

    def test_sources_job_pointing_nowhere_fails(self) -> None:
        self.set_sources(lambda d: d["jobs"]["governance"].update({"job": "missing-job"}))
        self.assertFailsWith("WF", "which does not exist")


class GovernedDocumentScopeTests(FixtureTestBase):
    def test_docs_outside_governed_dirs_are_not_box_checked(self) -> None:
        (self.root / "docs").mkdir()
        (self.root / "docs" / "notes.md").write_text("# no box here\n", encoding="utf-8")
        self.assertEqual(self.checks(), [])

    def test_governed_doc_under_products_without_box_fails(self) -> None:
        (self.root / "products" / "fixture" / "extra.md").write_text("# no box\n", encoding="utf-8")
        self.assertFailsWith("BOX", "needs five lines")


class YamlSubsetTests(unittest.TestCase):
    def test_parses_mappings_lists_and_scalars(self) -> None:
        doc = ci.parse_yaml(
            "name: demo\n"
            "on:\n"
            "  push:\n"
            "    branches:\n"
            "      - main\n"
            "jobs:\n"
            "  a:\n"
            "    timeout-minutes: 5\n"
            "    steps:\n"
            "      - name: one\n"
            "        timeout-minutes: 2\n"
            "        with:\n"
            "          persist-credentials: false\n"
            "      - run: python3 -m unittest  # trailing comment\n"
            "        timeout-minutes: 3\n"
        )
        self.assertEqual(doc["name"], "demo")
        self.assertEqual(doc["on"]["push"]["branches"], ["main"])
        steps = doc["jobs"]["a"]["steps"]
        self.assertEqual(steps[0]["timeout-minutes"], 2)
        self.assertEqual(steps[0]["with"], {"persist-credentials": False})
        self.assertEqual(steps[1]["run"], "python3 -m unittest")
        self.assertEqual(steps[1]["timeout-minutes"], 3)

    def test_hash_inside_a_quoted_value_is_kept(self) -> None:
        self.assertEqual(ci.parse_yaml('key: "a # b"\n'), {"key": "a # b"})

    def test_flow_collections_are_rejected(self) -> None:
        with self.assertRaises(ci.YamlError):
            ci.parse_yaml("branches: [main]\n")

    def test_tab_indentation_is_rejected(self) -> None:
        with self.assertRaises(ci.YamlError):
            ci.parse_yaml("a:\n\tb: 1\n")


if __name__ == "__main__":
    unittest.main()
