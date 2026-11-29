Decision: The Documenso envelope state design records the states the P5 evidence names and marks every other state and transition as unknown; it is a design, not coverage.
Evidence: products/documenso/tests.csv; governance/findings-index.json; governance/sources.json
Confidence: Medium - the named states come from the P5 alias evidence; the full envelope state machine was not read in P7, so unnamed states are explicitly unknown.
Scope: Documenso envelope signing and sealing; pins: P5 closeout c2378805 (alias evidence) and the P6 main 8dab837; no product stack was started.
Last verified: 2026-11-29 12:50 Asia/Colombo

# Documenso: envelope state and transitions

This is a formal design for R-DOC-SEAL, R-DOC-UPLOAD, R-DOC-WH and R-DOC-RL. Design is not coverage: every transition is uncovered until an owner-run session or an inventoried run covers it.

## States named by the evidence

- **SIGNED**: the first signature in a same-token race (named in the P5 alias for P6-DOC-RACE-002).
- **ALREADY_SIGNED**: a later submit with the same token (named in the same alias).
- **sealed**: the document is sealed once (the P5 alias says the race produces one seal).

Other states (draft, sent, pending, completed) are **unknown** in this design: P7 did not read the envelope model.

## Transitions

| From | Event | To | Named by | Status |
| --- | --- | --- | --- | --- |
| unknown (before first signature) | first valid signature | SIGNED | P5 alias evidence | pointer-only (P6 race not run in P7) |
| SIGNED | second signature, same token | ALREADY_SIGNED | P5 alias evidence | pointer-only |
| all signatures complete | seal | sealed (once) | P5 alias evidence | pointer-only |
| any | upload error | refused with a 4xx, or a 500 (see rca/doc-up-500.md) | P2 contract spec | the expected status is disputed; uncovered |
| any | webhook delivery | delivered or retried | P2 webhook spec (not read in P7) | unknown |
| any | repeated login or rate limit window | refused, then allowed after the window | P5 alias evidence (partial) | partial; window-reset edge uncovered |

## Uncovered on purpose

- Sealing twice under a race that is not the same token: not designed.
- Delivery retry after a failed webhook: unknown.
- The window-reset edge of the rate limit: uncovered (the P5 alias doc names it).

The owner session charters are in products/documenso/charters/.
