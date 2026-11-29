Decision: The Cal pack records what is known about the product's risks and tests from its reconciled ledgers; it makes a readiness recommendation only in readiness.md.
Evidence: products/cal/risks.csv; products/cal/tests.csv; governance/findings-index.json
Confidence: High - counts are generated from the CSVs; the pin is recorded from governance/sources.json; what is not run is stated as uncovered.
Scope: Cal only; pin: P5 closeout c2378805 (Cal lane in appsec-devsecops-pipeline); Cal's own product pin is not recorded in P7; the P5 ledger snapshot is governance/inventory/p5-cases.csv; P5 repo-wide scans are not assigned to any pack (see governance/decisions.md, D-11).
Last verified: 2026-11-29 12:30 Asia/Colombo

# Cal: strategy

## What the pack covers

- Risks owned by this pack (from the RTM spine): R-CAL-BOOK-RACE, R-CAL-OVERLAP, R-CAL-TZ, R-CAL-DAILY, R-CAL-CSV.
- Risk rows: products/cal/risks.csv. Each risk has an impact, a likelihood, a confidence, a mitigation, a residual decision and a review trigger.
- Test rows: products/cal/tests.csv. Each row carries its outcome, implementation status and, where not covered, a residual gap.

## Counts (generated)

- Test rows, all outcomes:
  - covered: <!-- count: products/cal/tests.csv outcome=covered = 11 -->
  - partial: <!-- count: products/cal/tests.csv outcome=partial = 1 -->
  - uncovered: <!-- count: products/cal/tests.csv outcome=uncovered = 5 -->
  - gated: <!-- count: products/cal/tests.csv outcome=gated = 3 -->
  - named-skip: <!-- count: products/cal/tests.csv outcome=named-skip = 0 -->
- Total test rows: <!-- count: products/cal/tests.csv case_id!=none = 20 -->

## Rules this pack follows

- The shared policy is policy/test-policy.md; this pack does not copy it.
- Aliases are not separate rows. Where a P5 case is an alias, its canonical ID is the row (see governance/findings-index.json).
- Embargoed items are not named here; the register holds their ID and status.
- The readiness call is in [readiness.md](readiness.md); the test plan is in [test-plan.md](test-plan.md); the generated matrix is [coverage-matrix.md](coverage-matrix.md).
