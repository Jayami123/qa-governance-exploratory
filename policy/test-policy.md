Decision: P7 adopts one shared test policy: severity and priority are kept apart, a pass means the check ran and matched its oracle, and a known defect stays visible as a non-pass until it is fixed.
Evidence: governance/scope.csv; governance/findings-index.json; tools/build_matrix.py
Confidence: Medium - each clause is traced to a portfolio origin read on 2026-11-29; the plan's own §05 text is off-repo and is not quoted here.
Scope: shared vocabulary and rules for the five product packs; applies to P5 and P6 ledger terms as they stand at p5-closeout and the P6 main head. Not a release rule.
Last verified: 2026-11-29 12:15 Asia/Colombo

# Test policy

This is the one shared policy. Product packs point here and must not copy it. Each clause names the portfolio origin it was traced to; the wording is P7's own.

## Severity and priority

Severity describes the defect's impact as its source recorded it (for example the `severity` field in `docs/findings/ledger.json` of the P5 pipeline). Priority is the owner's scheduling decision and is never inferred from severity. P7 records severity and leaves priority to the owner.

## What counts as a pass

A row passes only when the check ran, produced its oracle's result and that result matched. Plan, source or design alone is not a pass. In `tests.csv` a `covered` outcome needs `implementation_status=execution-evidence` and an evidence reference that resolves (`tools/build_matrix.py`).

## Known defects: expectedDefect and test.fail()

A test that asserts a known defect is expected to fail while the defect exists. The origin is the known-defect guard in the P5 pipeline (`src/kit/ci/known-defect.ts`) and the `test.fail()` usage in the P1 suite (`tests/documenso/auth/2fa.spec.ts`). The row stays visible as a non-pass. When the defect is fixed the test flips and the row must be re-classified, never silently made green.

## namedSkip

A skip is allowed only when it is named, with a reason, in the test source. The origin is the named cases in the P4 suite (`tests/l3/oauth/skipped.cases.ts`). In P7 the outcome `named-skip` requires `implementation_status=named-skip` and a residual gap. A named skip is never counted as covered.

## INCONCLUSIVE

When a run cannot decide between pass and fail (noise, missing signal, an unreliable baseline), the verdict is INCONCLUSIVE, not a pass and not a fail. The origin is the P6 tiered verdict (`src/load/tier-aa/verdict.ts`). An inconclusive run produces no coverage.

## INVALID runs

A run that breaks its own precondition (wrong environment, missing fixture, a broken pin) is INVALID and supports no outcome. The term INVALID is used in the P1 Documenso auth lane sources (`src/products/documenso/auth.ts`); P7 applies it to any run whose precondition fails. An INVALID run is recorded, never reused as a pass.

## Gated rows

A row whose check cannot run in the current setting (for example it needs a live product stack) has outcome `gated` and implementation status `gated`. It is reported as its own count and never as covered. The P5 ledger's `gated` status is the origin.

## Disclosure and redaction

Evidence that is held back is referred to by ID and status only. Redaction of secrets and of exploit detail is required before anything is published. The origin is the P1 known-bug evidence module (`src/core/known-bug-evidence.ts`), which handles redaction of evidence. An embargoed ID never appears outside an ID-and-status row (`governance/embargo-ids.json`).

## Definition of done

A governance row is done when it has an ID from the plan, an evidence reference that resolves offline, a residual gap if it is not covered, and a summary box if it is a governed document. Counts in prose carry a count marker that the checker verifies.

## Status vocabulary

Status is multidimensional. A single word never stands for all of it.

- Implementation: planned, source-present, execution-evidence, gated, named-skip, deferred, retired.
- Run outcome: covered, partial, uncovered, gated, named-skip (each its own count).
- Proof (product defects): confirmed, suspected, verified-control, gated, not-built, pointer-only.
- Upstream: not-recorded, not-filed, filed, held.
- Disclosure: public, headline-only, held-private, deferred, status-conflict, embargoed.
- Decision: recommended, awaiting owner, owner-accepted. A recommendation is never recorded as owner-accepted by the builder.
