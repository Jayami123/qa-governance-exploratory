Decision: The owner runs this session locally with the harness; the runbook says how, and P7 does not start any product.
Evidence: products/twenty/charters/charter-tw-sandbox.md; sessions/TEMPLATE.md; governance/sources.json
Confidence: High - the runbook gives setup steps that point at the harness documentation rather than copying commands P7 has not run.
Scope: twenty owner-run session; harness path D:\Jayami\Portfolio\qa-portfolio-harness; pin harness v0.6.14 (tag); Twenty product version: record at the session; time box at most 90 minutes.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Runbook: Twenty: sandbox boundary between tenants

## Mission

Whether a user in one tenant's sandbox can read or change another tenant's rows, and whether the planned RLS case is needed.

## Oracle

A user in tenant A cannot read or change tenant B's rows; a refused request is the expected result.

## Pin

harness v0.6.14 (tag); Twenty product version: record at the session. Read the pinned harness README (tag v0.6.14) for the exact start and stop commands; P7 does not restate them, because they are the harness's to change.

## Time box

At most 90 minutes. Record the actual time, even if shorter.

## Setup

1. Work in the local harness checkout: D:\Jayami\Portfolio\qa-portfolio-harness. Check out the tag v0.6.14 first.
2. Follow the harness README to start only the stack this charter needs. Do not start other products.
3. The Twenty stack is started by the harness on the maintainer's machine; P7 does not start it.
4. Confirm the product is reachable and the pin matches before the first observation; if it does not, the session is INVALID (see policy/test-policy.md).

## What to capture

Each request, its status, and the tenant identifiers used; any row that crossed the boundary, with its ID only.

Do not capture secrets, tokens, or personal data. Redact before writing the notes.

## Where the notes go

Write the session note from sessions/TEMPLATE.md to products/twenty/sessions/ with the date in the file name (for example 2026-12-01-charter-tw-sandbox.md). Then add any new rows to products/twenty/tests.csv or risks.csv only with owner approval, and cite the note's evidence.

## After the session

Tell the maintainer the run is done so the readiness call can be reviewed under its review trigger (products/twenty/readiness.md). The call is not changed by the session alone.
