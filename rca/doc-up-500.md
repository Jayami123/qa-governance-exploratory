Decision: The Documenso upload 500 (canonical PB-DOC-001) is an established behaviour with an unestablished mechanism: uploads that fail for client reasons answer 500, and the cause of that mapping is not yet proven; the systemic fix is to separate client errors from server failures at the upload boundary.
Evidence: products/documenso/risks.csv; governance/findings-index.json; governance/sources.json
Confidence: Medium - the observed answer is stated in P2's own spec and its closeout; the mechanism (a catch-all error mapping at the cited lines) is P2's reading, not re-verified in P7, so it stays a hypothesis here.
Scope: Documenso upload, product pin unrecorded in P7; P2 main dd4a727; P2 closeout ledger row for PB-DOC-001 (proven; draft; not filed); no product run was made in P7.
Last verified: 2026-11-29 12:50 Asia/Colombo

# RCA: Documenso upload returns 500 for client errors (PB-DOC-001)

## Observed evidence

- The P2 contract spec states that the proven answer for an upload error is a 500 "Upload failed" (its own assertion in the zero-byte case). The spec names four failure inputs for which a 4xx is the expected contract: a zero-byte PDF, an executable renamed to .pdf, a truncated PDF, and an encrypted PDF. Each case is recorded as a known product bug.
- The P2 closeout ledger records PB-DOC-001 as proven, with the status "draft; not filed". The ID is canonical in P7 (governance/findings-index.json).
- The spec's comment cites a line range of the product's files handler as the source of the 500. P7 did not read that line range.

## Established (by the evidence above)

- For the four named inputs, the observed answer is 500, not 4xx. This is observed behaviour, reported by P2; P7 has not re-run it.

## Not established (hypotheses, kept separate)

- **H1, catch-all mapping.** Every error on the upload path is mapped to one 500 response. Consistent with the spec's comment; not verified. Would be confirmed by reading the handler and by one run that returns a distinct status for a distinct failure.
- **H2, validation after storage.** Validation of the file happens after the storage step, so a storage failure and an input failure share one response. Not verified. Would be confirmed by a run that makes storage fail on purpose.
- **H3, the 4xx contract was never specified.** The product has no written status contract for upload errors, so 500 is the default. Not verified. Would be confirmed by the owner's contract document, if one exists.

No five-whys chain is written: the mechanism is not established, so a causal chain would be invented.

## Systemic recommendations (for the owner)

1. At the upload boundary, separate client input errors (4xx) from server failures (5xx). The four named inputs are the first regression set.
2. Write the upload status contract as a table, one row per error class, and make the P2 contract spec assert that table.
3. Keep PB-DOC-001 as the single canonical ID. Do not file it upstream from P7; the owner decides when and how.
4. Confirm H1 to H3 in the owner-run session in products/documenso/charters/charter-doc-upload-500.md before any fix is proposed.

## What this RCA does not claim

- It does not claim a fix, a root cause, or an upstream filing.
- It does not claim any run in P7. The evidence is P2's spec and closeout, pinned at P2 main dd4a727.
