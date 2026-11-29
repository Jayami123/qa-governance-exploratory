Decision: The AI agent stack (P4) test plan describes how each row is executed or reviewed; it does not claim any row has run beyond its recorded evidence.
Evidence: products/ai-agent-stack/tests.csv; products/ai-agent-stack/coverage-matrix.md; governance/quality-gates.md
Confidence: High - the plan repeats the CSV's own states; the next steps are owner-run sessions and are not claimed.
Scope: AI agent stack (P4); pin: P4 v1.0.0 (8963e13 in ai-agent-mcp-eval-suite); no P4 run is inventoried in P7; execution happens on owner-run harness stacks, not in P7 CI.
Last verified: 2026-11-29 12:30 Asia/Colombo

# AI agent stack (P4): test plan

## How rows are executed

- Rows with `execution-evidence` cite a P5 ledger row (via governance/inventory/p5-cases.csv) that records a CI run. They are covered as far as that run shows.
- Rows with `gated` need a setting P7 does not run. They are run in an owner-run session (see [readiness.md](readiness.md) for the session list).
- Rows with `planned` are not built or not run. Each has a residual gap; none is covered.
- Rows with `source-present` or pointer-only evidence were located by name in a sibling repository. They are not counted as covered until a run is inventoried.

## Owner-run sessions

Owner-run session for the approval-decision charter (products/ai-agent-stack/charters/, Phase 4).

## What is not in this plan

- P5 repository-wide scans (not assigned to a pack; see governance/decisions.md D-11).
- Any product stack start. P7 never starts a product, Docker or the harness.
