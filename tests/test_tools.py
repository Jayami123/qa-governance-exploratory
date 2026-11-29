"""Smoke tests against this repository itself: the real checker and matrix check must pass."""

from __future__ import annotations

import contextlib
import io
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import build_matrix as bm  # noqa: E402
import check_integrity as ci  # noqa: E402


class RepositoryTests(unittest.TestCase):
    def test_repository_integrity_check_passes(self) -> None:
        report, _stats = ci.run_checks(REPO_ROOT)
        self.assertEqual(report.errors, [])

    def test_repository_matrix_check_passes(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = bm.main(["--root", str(REPO_ROOT), "--check"])
        self.assertEqual(code, 0, out.getvalue())

    def test_repository_workflow_declares_budget_and_pins(self) -> None:
        raw = (REPO_ROOT / ".github" / "workflows" / "governance.yml").read_text(encoding="utf-8")
        document = ci.parse_yaml(raw)
        job = document["jobs"]["governance"]
        self.assertEqual(job["runs-on"], "ubuntu-24.04")
        caps = sum(step["timeout-minutes"] for step in job["steps"])
        self.assertGreaterEqual(job["timeout-minutes"] - caps, ci.MARGIN_MINUTES)

    def test_phase1_ledgers_are_present(self) -> None:
        for name in ("scope.csv", "scope.md", "rtm-spine.csv", "findings-index.json", "decisions.md", "sources.json", "embargo-ids.json"):
            matches = list((REPO_ROOT / "governance").glob(name))
            self.assertTrue(matches, f"governance/{name} must exist after Phase 1")

    def test_repository_has_no_package_manifests(self) -> None:
        for name in ("package.json", "requirements.txt", "package-lock.json", "pyproject.toml", ".nvmrc"):
            self.assertFalse((REPO_ROOT / name).exists(), f"{name} must not exist in Phase 0")


if __name__ == "__main__":
    unittest.main()
