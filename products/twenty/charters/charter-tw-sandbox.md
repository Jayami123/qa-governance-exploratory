Decision: This charter aims one owner-run exploratory session at one named uncertainty; it records what to look for and what would settle it, and it makes no claim that the session has run.
Evidence: products/twenty/readiness.md; governance/decisions.md; products/twenty/test-plan.md
Confidence: Medium - the uncertainty is named from the pack's readiness conditions; the oracle is stated from the design, and the product's own answer is unknown until the session.
Scope: twenty pack; harness v0.6.14 (tag); Twenty product version: record at the session; time box at most 90 minutes; owner-run on the harness stack, not in P7 CI.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Charter: Twenty: sandbox boundary between tenants

- Risk: R-TW-SANDBOX; R-TW-RLS
- Uncertainty: Whether a user in one tenant's sandbox can read or change another tenant's rows, and whether the planned RLS case is needed.
- Design it draws on: [test-plan.md](../../../products/twenty/test-plan.md)
- Oracle: A user in tenant A cannot read or change tenant B's rows; a refused request is the expected result.
- Method: owner-run exploratory session; notes follow sessions/TEMPLATE.md.
- Runbook: [RUNBOOK](../sessions/RUNBOOK-charter-tw-sandbox.md)
- Status: **not run**. No session note exists for this charter. The result is recorded only when the owner drops the notes in products/twenty/sessions/.
