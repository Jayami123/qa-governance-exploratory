"""Phase 1 tests: the evidence spine, scope ledger, RTM spine and findings index.

Each test copies the real governance tree (and the workflow it declares) into a temporary
repository, seeds one defect and asserts the checker's verdict. The unmodified copy must pass.
"""

from __future__ import annotations

import csv
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import check_integrity as ci  # noqa: E402

APPSEC_RUN = "https://github.com/Jayami123/appsec-devsecops-pipeline/actions/runs/42996226683"


class RealLedgerCopy(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "repo"
        self.root.mkdir()
        shutil.copytree(REPO_ROOT / "governance", self.root / "governance")
        shutil.copytree(REPO_ROOT / ".github", self.root / ".github")
        shutil.copytree(REPO_ROOT / "docs", self.root / "docs")
        shutil.copytree(REPO_ROOT / "tools", self.root / "tools")
        for name in ("README.md", "AGENTS.md", "CLAUDE.md"):
            (self.root / name).write_text((REPO_ROOT / name).read_text(encoding="utf-8"), encoding="utf-8")
        (self.root / "products").mkdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def errors(self) -> list[str]:
        report, _ = ci.run_checks(self.root)
        return report.errors

    def edit(self, rel: str, old: str, new: str) -> None:
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text, f"edit target missing in {rel}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")

    def rows(self, rel: str) -> list[dict]:
        with (self.root / rel).open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))

    def write_rows(self, rel: str, rows: list[dict]) -> None:
        with (self.root / rel).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

    def assertCodeFragment(self, code: str, fragment: str) -> None:
        errors = self.errors()
        self.assertTrue(any(e.startswith(f"[{code}]") and fragment in e for e in errors), f"expected {fragment!r}; got {errors}")


class CleanCopyTests(RealLedgerCopy):
    def test_unmodified_copy_passes(self) -> None:
        self.assertEqual(self.errors(), [])

    def test_twenty_seven_csv_rows_and_one_held_row_make_the_plan_list(self) -> None:
        ids = [row["id"] for row in self.rows("governance/scope.csv")]
        self.assertEqual(len(ids), 27)
        held = {entry["id"] for entry in json.loads((self.root / "governance/embargo-ids.json").read_text())["entries"]}
        self.assertIn("P7-DEF-006", held)
        self.assertNotIn("P7-DEF-006", ids)

    def test_all_five_p5_waiting_rows_are_reconciled_to_keep(self) -> None:
        rows = {row["id"]: row for row in self.rows("governance/scope.csv")}
        for ident in ("P7-CHARTER-002", "P7-CHARTER-006", "P7-DEF-001", "P7-DEF-002", "P7-DEF-004"):
            self.assertEqual(rows[ident]["nov8_disposition"], "DEFER")
            self.assertEqual(rows[ident]["phase1_disposition"], "KEEP")

    def test_every_p5_planned_rtm_key_has_an_actual_state(self) -> None:
        rows = {row["rtm_key"]: row for row in self.rows("governance/rtm-spine.csv")}
        for key in ("R-CAL-DAILY", "R-CAL-CSV", "R-MED-STRIPE", "R-TW-SANDBOX", "R-TW-RLS", "R-TW-BRUTE"):
            self.assertIn(rows[key]["actual_state"], ci.RTM_STATES)
            self.assertNotEqual(rows[key]["actual_state"], "planned")

    def test_alias_targets_are_canonical_and_not_double_counted(self) -> None:
        canonical, aliases = ci.load_findings_index(self.root, ci.Report(), [])
        self.assertTrue(canonical.isdisjoint(aliases))
        for row in self.rows("governance/scope.csv"):
            if row["role"] == "alias":
                self.assertIn(row["target"], canonical)


class SourcesTests(RealLedgerCopy):
    def test_suite_run_in_inventory_resolves_offline(self) -> None:
        sources = json.loads((self.root / "governance/sources.json").read_text())
        report = ci.Report()
        resolved = ci.make_resolver(self.root, ci.load_sources(self.root, report))
        self.assertIsNone(resolved(APPSEC_RUN))

    def test_suite_run_not_in_inventory_fails(self) -> None:
        report = ci.Report()
        resolved = ci.make_resolver(self.root, ci.load_sources(self.root, report))
        self.assertIsNotNone(resolved("https://github.com/Jayami123/appsec-devsecops-pipeline/actions/runs/1"))

    def test_suite_pin_must_be_a_full_sha(self) -> None:
        path = self.root / "governance/sources.json"
        data = json.loads(path.read_text())
        data["suites"]["api-webhook-db-test-suite"]["main"] = "dd4a727"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertCodeFragment("SRC", "main must be a full 40-character commit SHA")

    def test_suite_release_link_needs_an_inventoried_release(self) -> None:
        report = ci.Report()
        resolved = ci.make_resolver(self.root, ci.load_sources(self.root, report))
        self.assertIsNotNone(resolved("https://github.com/Jayami123/appsec-devsecops-pipeline/releases/tag/p5-closeout"))


class ScopeTests(RealLedgerCopy):
    def test_missing_plan_id_fails(self) -> None:
        rows = [row for row in self.rows("governance/scope.csv") if row["id"] != "P7-GOV-001"]
        self.write_rows("governance/scope.csv", rows)
        self.assertCodeFragment("GOV", "scope ID P7-GOV-001 is neither in scope.csv nor a held embargo row")

    def test_alias_with_unknown_target_fails(self) -> None:
        rows = self.rows("governance/scope.csv")
        for row in rows:
            if row["id"] == "P7-DEF-005":
                row["target"] = "PB-DOC-999"
        self.write_rows("governance/scope.csv", rows)
        self.assertCodeFragment("GOV", "a canonical target in findings-index.json")

    def test_embargoed_id_in_scope_csv_fails(self) -> None:
        with (self.root / "governance/scope.csv").open("a", encoding="utf-8") as handle:
            handle.write("P7-DEF-006,DEFER,KEEP,canonical,-,plan-off-repo,x,y\n")
        self.assertCodeFragment("EMB", "CSV ledgers never carry embargoed rows")

    def test_bad_nov8_total_fails(self) -> None:
        rows = self.rows("governance/scope.csv")
        for row in rows:
            if row["id"] == "P7-CHARTER-001":
                row["nov8_disposition"] = "DEFER"
        self.write_rows("governance/scope.csv", rows)
        self.assertCodeFragment("GOV", "nov8 counts are")


class RtmAndFindingsTests(RealLedgerCopy):
    def test_p5_planned_key_left_as_planned_fails(self) -> None:
        rows = self.rows("governance/rtm-spine.csv")
        for row in rows:
            if row["rtm_key"] == "R-TW-RLS":
                row["actual_state"] = "planned"
        self.write_rows("governance/rtm-spine.csv", rows)
        self.assertCodeFragment("GOV", "needs its actual ledger state")

    def test_headline_only_item_with_other_wording_fails(self) -> None:
        self.edit(
            "governance/findings-index.json",
            "a mass-assignment finding on Twenty. Detail held.",
            "a mass-assignment finding on Twenty with the full detail.",
        )
        self.assertCodeFragment("GOV", "headline is not the permitted wording")

    def test_alias_listed_as_canonical_fails(self) -> None:
        self.edit("governance/findings-index.json", '"id": "P6-DOC-RACE-002"', '"id": "P5-DOC-TOK-001"')
        self.assertCodeFragment("GOV", "canonical and an alias")


class EmbargoScopeTests(RealLedgerCopy):
    def test_embargo_statuses_are_the_disclosure_vocabulary(self) -> None:
        self.assertEqual(ci.EMBARGO_STATUSES, ("embargoed", "held-private", "deferred", "status-conflict"))

    def test_embargoed_id_in_findings_index_fails(self) -> None:
        self.edit("governance/findings-index.json", '"id": "P2-DOC-SIG-001"', '"id": "P2-DOC-SIG-001", "note": "P6-TW-RACE-004"')
        self.assertCodeFragment("EMB", "P6-TW-RACE-004")


if __name__ == "__main__":
    unittest.main()
