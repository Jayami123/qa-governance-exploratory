Decision: This charter aims one owner-run exploratory session at one named uncertainty; it records what to look for and what would settle it, and it makes no claim that the session has run.
Evidence: products/ai-agent-stack/readiness.md; governance/decisions.md; products/ai-agent-stack/formal-design/approval-decision-state.md
Confidence: Medium - the uncertainty is named from the pack's readiness conditions; the oracle is stated from the design, and the product's own answer is unknown until the session.
Scope: ai-agent-stack pack; P4 v1.0.0 (8963e13); harness v0.6.14 for the stack; time box at most 90 minutes; owner-run on the harness stack, not in P7 CI.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Charter: AI agent stack: the approval decision path

- Risk: none seeded in the RTM spine (see governance/decisions.md D-12)
- Uncertainty: Whether an allowlisted call skips approval as the P4 suite names, and what a timed-out approval does when it is answered late.
- Design it draws on: [approval-decision-state.md](../../../products/ai-agent-stack/formal-design/approval-decision-state.md)
- Oracle: A call that needs approval must stay pending until an operator decides; an allowlisted call is the only one that skips the prompt; a timed-out approval must not be executed.
- Method: owner-run exploratory session; notes follow sessions/TEMPLATE.md.
- Runbook: [RUNBOOK](../sessions/RUNBOOK-charter-ai-approval-decision.md)
- Status: **not run**. No session note exists for this charter. The result is recorded only when the owner drops the notes in products/ai-agent-stack/sessions/.
