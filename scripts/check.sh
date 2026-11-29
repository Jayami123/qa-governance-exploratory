#!/usr/bin/env bash
# Stable entry point for the repository check. Python standard library only.
# Runs the same commands as .github/workflows/governance.yml, plus both tools against the fixture repo.
set -euo pipefail

cd "$(dirname "$0")/.."
PY="${PYTHON:-python3}"

echo "== unit tests"
"$PY" -m unittest discover -s tests -v

echo "== coverage matrices (regenerate; fails on any diff)"
"$PY" tools/build_matrix.py
if [ -n "$(git status --porcelain -- products 2>/dev/null || true)" ]; then
  echo "coverage matrices differ from the committed files; review and commit the regenerated output" >&2
  exit 1
fi

echo "== integrity checker (repository)"
"$PY" tools/check_integrity.py

echo "== both tools against the synthetic fixture repository"
"$PY" tools/build_matrix.py --root tests/fixtures/good-repo --check
"$PY" tools/check_integrity.py --root tests/fixtures/good-repo

echo "repo check passed"
