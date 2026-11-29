Decision: The AI agent stack (P4) pack records what is known about the product's risks and tests from its reconciled ledgers; it makes a readiness recommendation only in readiness.md.
Evidence: products/ai-agent-stack/risks.csv; products/ai-agent-stack/tests.csv; governance/findings-index.json
Confidence: High - counts are generated from the CSVs; the pin is recorded from governance/sources.json; what is not run is stated as uncovered.
Scope: AI agent stack (P4) only; pin: P4 v1.0.0 (8963e13 in ai-agent-mcp-eval-suite); no P4 run is inventoried in P7; the P5 ledger snapshot is governance/inventory/p5-cases.csv; P5 repo-wide scans are not assigned to any pack (see governance/decisions.md, D-11).
Last verified: 2026-11-29 12:30 Asia/Colombo

# AI agent stack (P4): strategy

## What the pack covers

- Risks owned by this pack (from the RTM spine): none seeded in the RTM spine.
- Risk rows: products/ai-agent-stack/risks.csv. Each risk has an impact, a likelihood, a confidence, a mitigation, a residual decision and a review trigger.
- Test rows: products/ai-agent-stack/tests.csv. Each row carries its outcome, implementation status and, where not covered, a residual gap.

## Counts (generated)

- Test rows, all outcomes:
  - covered: <!-- count: products/ai-agent-stack/tests.csv outcome=covered = 0 -->
  - partial: <!-- count: products/ai-agent-stack/tests.csv outcome=partial = 0 -->
  - uncovered: <!-- count: products/ai-agent-stack/tests.csv outcome=uncovered = 0 -->
  - gated: <!-- count: products/ai-agent-stack/tests.csv outcome=gated = 0 -->
  - named-skip: <!-- count: products/ai-agent-stack/tests.csv outcome=named-skip = 0 -->
- Total test rows: <!-- count: products/ai-agent-stack/tests.csv case_id!=none = 0 -->

## Rules this pack follows

- The shared policy is policy/test-policy.md; this pack does not copy it.
- Aliases are not separate rows. Where a P5 case is an alias, its canonical ID is the row (see governance/findings-index.json).
- Embargoed items are not named here; the register holds their ID and status.
- The readiness call is in [readiness.md](readiness.md); the test plan is in [test-plan.md](test-plan.md); the generated matrix is [coverage-matrix.md](coverage-matrix.md).
