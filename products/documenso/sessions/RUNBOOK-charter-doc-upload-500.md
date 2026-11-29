Decision: The owner runs this session locally with the harness; the runbook says how, and P7 does not start any product.
Evidence: products/documenso/charters/charter-doc-upload-500.md; sessions/TEMPLATE.md; governance/sources.json
Confidence: High - the runbook gives setup steps that point at the harness documentation rather than copying commands P7 has not run.
Scope: documenso owner-run session; harness path D:\Jayami\Portfolio\qa-portfolio-harness; pin harness v0.6.14 (tag); Documenso product version: record at the session; time box at most 90 minutes.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Runbook: Documenso: upload errors answer 500 (PB-DOC-001)

## Mission

Which upload error classes answer 500, and whether the four named client-error inputs get a 4xx from the current product (H1 to H3 in rca/doc-up-500.md).

## Oracle

A client error (zero-byte PDF, renamed executable, truncated PDF, encrypted PDF) should answer 4xx; the 500 is the defect being checked, so a 500 is recorded as confirming the known behaviour, not as a new finding.

## Pin

harness v0.6.14 (tag); Documenso product version: record at the session. Read the pinned harness README (tag v0.6.14) for the exact start and stop commands; P7 does not restate them, because they are the harness's to change.

## Time box

At most 90 minutes. Record the actual time, even if shorter.

## Setup

1. Work in the local harness checkout: D:\Jayami\Portfolio\qa-portfolio-harness. Check out the tag v0.6.14 first.
2. Follow the harness README to start only the stack this charter needs. Do not start other products.
3. The Documenso stack is started by the harness on the maintainer's machine; P7 does not start it.
4. Confirm the product is reachable and the pin matches before the first observation; if it does not, the session is INVALID (see policy/test-policy.md).

## What to capture

Each upload's HTTP status and body; the server log line for each failure; whether the file was stored.

Do not capture secrets, tokens, or personal data. Redact before writing the notes.

## Where the notes go

Write the session note from sessions/TEMPLATE.md to products/documenso/sessions/ with the date in the file name (for example 2026-12-01-charter-doc-upload-500.md). Then add any new rows to products/documenso/tests.csv or risks.csv only with owner approval, and cite the note's evidence.

## After the session

Tell the maintainer the run is done so the readiness call can be reviewed under its review trigger (products/documenso/readiness.md). The call is not changed by the session alone.
