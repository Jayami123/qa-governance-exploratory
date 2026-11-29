Decision: This charter aims one owner-run exploratory session at one named uncertainty; it records what to look for and what would settle it, and it makes no claim that the session has run.
Evidence: products/documenso/readiness.md; governance/decisions.md; rca/doc-up-500.md
Confidence: Medium - the uncertainty is named from the pack's readiness conditions; the oracle is stated from the design, and the product's own answer is unknown until the session.
Scope: documenso pack; harness v0.6.14 (tag); Documenso product version: record at the session; time box at most 90 minutes; owner-run on the harness stack, not in P7 CI.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Charter: Documenso: upload errors answer 500 (PB-DOC-001)

- Risk: R-DOC-UPLOAD
- Uncertainty: Which upload error classes answer 500, and whether the four named client-error inputs get a 4xx from the current product (H1 to H3 in rca/doc-up-500.md).
- Design it draws on: [doc-up-500.md](../../../rca/doc-up-500.md)
- Oracle: A client error (zero-byte PDF, renamed executable, truncated PDF, encrypted PDF) should answer 4xx; the 500 is the defect being checked, so a 500 is recorded as confirming the known behaviour, not as a new finding.
- Method: owner-run exploratory session; notes follow sessions/TEMPLATE.md.
- Runbook: [RUNBOOK](../sessions/RUNBOOK-charter-doc-upload-500.md)
- Status: **not run**. No session note exists for this charter. The result is recorded only when the owner drops the notes in products/documenso/sessions/.
