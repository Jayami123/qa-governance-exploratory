"""Unit tests for tools/build_matrix.py, run against a copy of the synthetic fixture repo."""

from __future__ import annotations

import contextlib
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR.parent / "tools"))

import build_matrix as bm  # noqa: E402

FIXTURE = TESTS_DIR / "fixtures" / "good-repo"


class MatrixTestBase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "repo"
        shutil.copytree(FIXTURE, self.root)
        self.product = self.root / "products" / "fixture"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def edit(self, name: str, old: str, new: str) -> None:
        path = self.product / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text, f"fixture edit target missing in {name}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")

    def run_main(self, *args: str) -> tuple[int, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = bm.main(["--root", str(self.root), *args])
        return code, out.getvalue() + err.getvalue()


class SchemaAndCountTests(MatrixTestBase):
    def test_fixture_loads_without_problems(self) -> None:
        risks, tests, problems = bm.load_product(self.product)
        self.assertEqual(problems, [])
        self.assertEqual(len(risks), 2)
        self.assertEqual(len(tests), 5)

    def test_each_outcome_is_counted_as_its_own_denominator(self) -> None:
        _risks, tests, _problems = bm.load_product(self.product)
        counts = {outcome: sum(1 for t in tests if t["outcome"] == outcome) for outcome in bm.OUTCOMES}
        self.assertEqual(counts, {"covered": 1, "partial": 1, "uncovered": 1, "gated": 1, "named-skip": 1})

    def test_generated_matrix_has_no_blended_percentage(self) -> None:
        _risks, tests, _problems = bm.load_product(self.product)
        text = bm.render("fixture", tests, "2026-11-29 11:40 Asia/Colombo")
        self.assertNotIn("%", text)

    def test_gated_and_named_skip_are_not_counted_as_covered(self) -> None:
        _risks, tests, _problems = bm.load_product(self.product)
        covered = [t["case_id"] for t in tests if t["outcome"] == "covered"]
        self.assertEqual(covered, ["FIX-001"])

    def test_bad_header_is_rejected(self) -> None:
        self.edit("tests.csv", "case_id,subcase_id", "case_id,sub")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("header must be" in p for p in problems))

    def test_unknown_outcome_is_rejected(self) -> None:
        self.edit("tests.csv", "FIX-005,a,FIX-R-002,fixture-suite,,planned,uncovered", "FIX-005,a,FIX-R-002,fixture-suite,,planned,passed")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("outcome 'passed'" in p for p in problems))

    def test_covered_without_execution_evidence_is_rejected(self) -> None:
        self.edit("tests.csv", "execution-evidence,covered,", "source-present,covered,")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("covered needs implementation_status=execution-evidence" in p for p in problems))

    def test_covered_without_evidence_ref_is_rejected(self) -> None:
        self.edit("tests.csv", "https://github.com/Jayami123/qa-governance-exploratory/actions/runs/1234567,execution-evidence", ",execution-evidence")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("non-empty evidence_ref" in p for p in problems))

    def test_gated_outcome_needs_gated_status(self) -> None:
        self.edit("tests.csv", "gated,gated,gated on", "planned,gated,gated on")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("gated needs implementation_status=gated" in p for p in problems))

    def test_uncovered_row_needs_residual_gap(self) -> None:
        self.edit("tests.csv", "planned,uncovered,not yet written", "planned,uncovered,")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("needs a residual_gap" in p for p in problems))

    def test_production_style_case_id_is_rejected(self) -> None:
        self.edit("tests.csv", "FIX-001,a,", "P1-001,a,")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("case_id 'P1-001' is not a valid ID" in p for p in problems))

    def test_plan_style_case_and_risk_ids_are_accepted(self) -> None:
        self.assertTrue(bm.valid_id("P5-CAL-WH-002"))
        self.assertTrue(bm.valid_id("P7-CHARTER-001"))
        self.assertTrue(bm.valid_id("R-CAL-BOOK-RACE"))
        self.assertTrue(bm.valid_id("P4-LIBRECHAT-ADVISORY"))
        self.assertTrue(bm.valid_id("PB-DOC-001"))
        self.assertTrue(bm.valid_id("P5-CAL-2FA-001"))
        self.assertTrue(bm.valid_id("FIX-001"))
        self.assertFalse(bm.valid_id("P1-001"))
        self.assertFalse(bm.valid_id("p5-cal-wh-002"))

    def test_unknown_risk_reference_is_rejected(self) -> None:
        self.edit("tests.csv", "FIX-005,a,FIX-R-002", "FIX-005,a,FIX-R-009")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("is not in risks.csv" in p for p in problems))

    def test_bare_numeric_score_is_rejected(self) -> None:
        self.edit("risks.csv", "Impact anchored to the fixture rubric: a wrong status would mislead one reader", "3")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("bare score" in p for p in problems))

    def test_duplicate_case_and_subcase_is_rejected(self) -> None:
        self.edit("tests.csv", "FIX-002,a,", "FIX-001,a,")
        _risks, _tests, problems = bm.load_product(self.product)
        self.assertTrue(any("duplicate case and subcase" in p for p in problems))


class MatrixFileTests(MatrixTestBase):
    def test_committed_fixture_matrix_is_up_to_date(self) -> None:
        code, output = self.run_main("--check")
        self.assertEqual(code, 0, output)

    def test_regeneration_is_deterministic(self) -> None:
        first = (self.product / "coverage-matrix.md").read_bytes()
        code, output = self.run_main()
        self.assertEqual(code, 0, output)
        self.assertEqual((self.product / "coverage-matrix.md").read_bytes(), first)

    def test_stale_matrix_fails_check(self) -> None:
        self.edit("tests.csv", "FIX-005,a,FIX-R-002,fixture-suite,,planned,uncovered,not yet written", "FIX-005,a,FIX-R-002,fixture-suite,,planned,uncovered,changed gap text")
        code, output = self.run_main("--check")
        self.assertEqual(code, 1, output)
        self.assertIn("missing or stale", output)

    def test_missing_matrix_fails_check(self) -> None:
        (self.product / "coverage-matrix.md").unlink()
        code, output = self.run_main("--check")
        self.assertEqual(code, 1, output)

    def test_invalid_input_exits_with_2(self) -> None:
        self.edit("tests.csv", "FIX-005,a,FIX-R-002,fixture-suite,,planned,uncovered", "FIX-005,a,FIX-R-002,fixture-suite,,planned,nope")
        code, _output = self.run_main("--check")
        self.assertEqual(code, 2)

    def test_empty_repository_has_nothing_to_generate(self) -> None:
        empty = Path(self._tmp.name) / "empty"
        (empty / "governance").mkdir(parents=True)
        shutil.copy(self.root / "governance" / "sources.json", empty / "governance" / "sources.json")
        code, output = self.run_main_at(empty, "--check")
        self.assertEqual(code, 0, output)
        self.assertIn("nothing to generate", output)

    def run_main_at(self, root: Path, *args: str) -> tuple[int, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = bm.main(["--root", str(root), *args])
        return code, out.getvalue() + err.getvalue()


if __name__ == "__main__":
    unittest.main()
