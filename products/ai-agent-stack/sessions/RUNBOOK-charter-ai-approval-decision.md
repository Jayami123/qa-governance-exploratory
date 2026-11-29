Decision: The owner runs this session locally with the harness; the runbook says how, and P7 does not start any product.
Evidence: products/ai-agent-stack/charters/charter-ai-approval-decision.md; sessions/TEMPLATE.md; governance/sources.json
Confidence: High - the runbook gives setup steps that point at the harness documentation rather than copying commands P7 has not run.
Scope: ai-agent-stack owner-run session; harness path D:\Jayami\Portfolio\qa-portfolio-harness; pin P4 v1.0.0 (8963e13); harness v0.6.14 for the stack; time box at most 90 minutes.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Runbook: AI agent stack: the approval decision path

## Mission

Whether an allowlisted call skips approval as the P4 suite names, and what a timed-out approval does when it is answered late.

## Oracle

A call that needs approval must stay pending until an operator decides; an allowlisted call is the only one that skips the prompt; a timed-out approval must not be executed.

## Pin

P4 v1.0.0 (8963e13); harness v0.6.14 for the stack. Read the pinned harness README (tag v0.6.14) for the exact start and stop commands; P7 does not restate them, because they are the harness's to change.

## Time box

At most 90 minutes. Record the actual time, even if shorter.

## Setup

1. Work in the local harness checkout: D:\Jayami\Portfolio\qa-portfolio-harness. Check out the tag v0.6.14 first.
2. Follow the harness README to start only the stack this charter needs. Do not start other products.
3. The P4 stack is started by the harness on the maintainer's machine; P7 does not start it.
4. Confirm the product is reachable and the pin matches before the first observation; if it does not, the session is INVALID (see policy/test-policy.md).

## What to capture

The approval state at each step; the allowlist contents before and after; the timer value used.

Do not capture secrets, tokens, or personal data. Redact before writing the notes.

## Where the notes go

Write the session note from sessions/TEMPLATE.md to products/ai-agent-stack/sessions/ with the date in the file name (for example 2026-12-01-charter-ai-approval-decision.md). Then add any new rows to products/ai-agent-stack/tests.csv or risks.csv only with owner approval, and cite the note's evidence.

## After the session

Tell the maintainer the run is done so the readiness call can be reviewed under its review trigger (products/ai-agent-stack/readiness.md). The call is not changed by the session alone.
