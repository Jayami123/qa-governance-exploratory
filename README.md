# p7-exploratory-governance

P7 is a documents-first governance capstone for an exploratory QA portfolio. It is not a new test suite. Its job is to record what the sibling suites evidence, what they do not, and what the maintainer decides. Every claim is traced to a source in this repository, and nothing here is a release approval.

**Status: Phase 0 (foundation).** This commit set holds the skeleton, two standard-library tools with unit tests, and the governance CI gate. Content arrives in later phases, and the front-layer page is written only in Phase 5.

## Tree

```text
policy/                 shared policy (Phase 2)
governance/             sources.json (CI runtime fields, run inventory); embargo-ids.json
defects/                defect records (Phase 2 onward)
rca/                    root-cause analyses (Phase 4)
products/<product>/     formal-design/, charters/, sessions/, risks.csv, tests.csv,
                        coverage-matrix.md (generated); products: cal, documenso,
                        medusa, twenty, ai-agent-stack
quality-report/         the quality report (Phase 5)
sessions/               session logs (Phase 4)
tools/                  build_matrix.py (coverage matrix), check_integrity.py (integrity checker)
tests/                  unit tests and the synthetic fixture repository (tests/fixtures/good-repo)
docs/                   summary-box spec and cloud-environment notes (not governed documents)
scripts/check.sh        the repository check
.github/workflows/      governance.yml, the pull request and main gate
```

## Run the check

The tools use Python 3.12 or newer and the standard library only. There are no packages to install.

```bash
bash scripts/check.sh
```

The script runs the unit tests, regenerates the coverage matrices and fails on any diff, runs the integrity checker, and runs both tools against the synthetic fixture. The same commands run in CI.

## Where the rules live

- [AGENTS.md](AGENTS.md): working rules for this repository, including scope, truthfulness, embargo, CI budget and git hygiene.
- [docs/summary-box.md](docs/summary-box.md): the five-line summary box that every governed document opens with.
- [docs/cloud-environments.md](docs/cloud-environments.md): how a cloud session finds this checkout and runs the check.

## What is not here yet

Product calls, suite numbers, risk and test ledgers, readiness calls and the claim audit each arrive in their own phase. Until then this repository contains no counts to quote.
