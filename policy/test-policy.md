Decision: P7 adopts one shared test policy: severity and priority are kept apart, a pass means the check ran and matched its oracle, a known defect stays visible as a non-pass until it is fixed, and mobile infrastructure reds are not product results.
Evidence: governance/scope.csv; governance/findings-index.json; tools/build_matrix.py
Confidence: Medium - each clause is traced to a portfolio origin read on 2026-11-29 (the mobile clauses on 2026-12-10); the plan's own §05 text is off-repo and is not quoted here.
Scope: shared vocabulary and rules for the five product packs; applies to P5 and P6 ledger terms as they stand at p5-closeout and the P6 main head, and to the P3 mobile-suite terms as they stand at p3-closeout (4f04420). Not a release rule.
Last verified: 2026-12-10 08:49 Asia/Colombo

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

## Mobile evidence (from P3)

Rules for reading a sibling mobile suite's results. They are rules, not risks; the risks are in governance/mobile-risk-notes.md. Each clause names its P3 origin; the wording is P7's own.

- **Infrastructure reds are not product results.** A run in which the emulator or the runner never reached the test (for example an `adb` connection refused at emulator start, or a setup screen that showed "No connection" before any case logic ran) is INVALID under the INVALID clause above. It supports no outcome and is not a product finding. A recurrence is escalated to the maintainer with the run ID, not re-run until it is green. The origin is P3's void rule for attempt 6 of run 47622089882 and its uncounted runner failure, run 48162370298 (docs/evidence/p3-closeout.md, "Re-runs").
- **Touch targets.** For all three apps, a control below 24 dp is a bug and a control from 24 to 48 dp is an OBSERVATION, logged and not asserted. This is the owner rule (D-17, R3); its origin is `P3-OT-OBS-1` and the withdrawal of `P3-OT-BUG-1` in the closeout label table. P3's Artefact and Bitwarden A11Y rows still assert 48 dp, pending a P3 follow-up, and the label of `P3-AF-BUG-003` stands only if a measured target is below 24 dp.
- **Known-defect markers.** A marker needs two valid observations and must fail the day the defect is gone. That fits the expectedDefect clause above, which is not repeated here. The origin is the P3 closeout lessons ("A known-bug marker needs two observations and fails with `DefectGone`").
- **Named skips for environment gaps.** A case the environment cannot run, for example no app lock at the pinned tag (`P3-AF-LOCK-001`) or no text-to-speech engine for the Read Aloud part of `P3-AF-LEAK-002`, stays a named skip with its reason. It is never counted as covered.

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
