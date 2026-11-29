Decision: The AI agent stack pack now records P4's catalogued cases as source-present rows and their risks as builder-proposed; none is covered, because no P4 run outcome was read in P7.
Evidence: products/ai-agent-stack/tests.csv; products/ai-agent-stack/risks.csv; governance/sources.json
Confidence: Medium - the case IDs and catalogue sizes come from P4's public files at 8963e13, and no P4 run outcome was read in P7, so D-10 is not the only reason; the risk IDs were owner-accepted as written (governance/decisions.md, D-10).
Scope: P4 agent-stack suite v1.0.0 (8963e13); catalogue: 164 cases = 102 unique ids in tests/l3/support/l3-cases.json plus 62 files tests/l4/**/*.e2e.ts (cited sources; 164 is the sum, not a P7 count); sample: first two ids per family, OAuth family not sampled; two cited runs inventoried in governance/sources.json.
Last verified: 2026-11-29 13:30 Asia/Colombo

# AI agent stack: strategy

## What the pack covers now

- Test rows: 16 source-present rows, two per family (sorted by id, OAuth family excluded), drawn from the P4 l3 catalogue. Each row says it is not yet mapped to an execution row.
- Risk rows: 8 builder-proposed risks (R-AI-*), one per P4 family, with impact, likelihood, confidence and a review trigger. The likelihood cites the family's catalogued count.
- Cited runs: two P4 run IDs cited by P4's own docs (docs/findings/l1-openclaw-stub-call.md and docs/findings/l3-outline.md). P7 records them and does not claim their outcomes; the docs' own wording is not re-read here.

## Counts (generated from products/ai-agent-stack/)

- Test rows by outcome: uncovered <!-- count: products/ai-agent-stack/tests.csv outcome=uncovered = 16 --> (none covered, partial, gated or named-skip).
- Risk rows by confidence: Medium <!-- count: products/ai-agent-stack/risks.csv confidence=Medium = 3 -->, Low <!-- count: products/ai-agent-stack/risks.csv confidence=Low = 5 -->.

## What is not in this pack yet

- The remaining catalogue (the other l3 ids, and the 62 L4 e2e files) has no rows. Their total is the cited catalogue size above.
- The OAuth family has no rows in this pass. The embargoed register governs the one OAuth-family ID that is held (governance/embargo-ids.json); nothing of it appears here.
- P4's "20 pinned known defects" claim is not reproduced as stated; the re-derived method gives 28 pins and 19 distinct IDs (see governance/claim-audit.md).

## Rules this pack follows

- The shared policy is policy/test-policy.md.
- The readiness call is in [readiness.md](readiness.md); the test plan is in [test-plan.md](test-plan.md); the generated matrix is [coverage-matrix.md](coverage-matrix.md). The formal design is products/ai-agent-stack/formal-design/approval-decision-state.md (it lands with the Phase 4 pull request).
