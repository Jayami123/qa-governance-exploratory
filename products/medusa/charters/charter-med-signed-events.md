Decision: This charter aims one owner-run exploratory session at one named uncertainty; it records what to look for and what would settle it, and it makes no claim that the session has run.
Evidence: products/medusa/readiness.md; governance/decisions.md; products/medusa/formal-design/state-order.md
Confidence: Medium - the uncertainty is named from the pack's readiness conditions; the oracle is stated from the design, and the product's own answer is unknown until the session.
Scope: medusa pack; harness v0.6.14 (tag); Medusa product version: record at the session; time box at most 90 minutes; owner-run on the harness stack, not in P7 CI.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Charter: Medusa: signed payment events and the safe state

- Risk: R-MED-STRIPE; R-MED-OVERSELL (no evidence located)
- Uncertainty: What state an order is in after a duplicate or forged signed payment event, and whether a second delivery changes the order.
- Design it draws on: [state-order.md](../../../products/medusa/formal-design/state-order.md)
- Oracle: A forged or duplicate signed event must not change the order's state; a valid first delivery moves the order to the safe state. The safe state itself is the open question.
- Method: owner-run exploratory session; notes follow sessions/TEMPLATE.md.
- Runbook: [RUNBOOK](../sessions/RUNBOOK-charter-med-signed-events.md)
- Status: **not run**. No session note exists for this charter. The result is recorded only when the owner drops the notes in products/medusa/sessions/.
