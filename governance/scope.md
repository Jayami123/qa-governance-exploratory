Decision: The plan's 28 IDs are carried here: the 27 non-embargoed IDs are rows in governance/scope.csv and one held-private ID is listed below as an ID-and-status row; Phase 1 reconciles the five P5-waiting DEFER rows to KEEP from the live P5 ledger.
Evidence: governance/scope.csv; governance/findings-index.json; governance/embargo-ids.json; governance/sources.json
Confidence: High - the counts are generated from the CSV and checked by tools/check_integrity.py; the reconciliation reads the P5 ledger at p5-closeout, not a live run.
Scope: P7 Master Plan v2.0 (24 Nov 2026) ID list only; P5 ledger at p5-closeout (c2378805); no product run or session is claimed here.
Last verified: 2026-11-29 12:15 Asia/Colombo

# Scope: the plan's ID list and its Phase 1 disposition

## Columns of scope.csv

- `id`: the plan ID, never renumbered.
- `nov8_disposition`: the 8 Nov disposition (KEEP, ALIAS, DEFER or DROP).
- `phase1_disposition`: KEEP, ALIAS or TOMBSTONE in the CSV. A held row is outside the CSV (see below).
- `role`: canonical, alias or tombstone. An alias names its canonical ID in `target`.
- `evidence_repo`: a suite key from governance/sources.json, `this-repo` (a path in this repository, checked to exist), or `plan-off-repo` (the plan itself, not checked offline).
- `evidence_pointer` and `note`: the pointer and a short reason.

## Counts

Each count below is generated from governance/scope.csv by the integrity tool.

- KEEP in the CSV: <!-- count: governance/scope.csv phase1_disposition=KEEP = 24 -->
- ALIAS in the CSV: <!-- count: governance/scope.csv phase1_disposition=ALIAS = 2 -->
- Tombstone in the CSV: <!-- count: governance/scope.csv phase1_disposition=TOMBSTONE = 1 -->
- 8 Nov DEFER in the CSV (all five reconciled to KEEP): <!-- count: governance/scope.csv nov8_disposition=DEFER = 5 -->

Aliases are counted once. The alias IDs are not canonical rows, so they never add to the canonical KEEP count.

## Held row (embargoed; ID and status only)

| P7-DEF-006 | held-private |

## Reconciled rows

Five rows were DEFER, waiting on P5. Each is recomputed from the P5 ledger and is now KEEP: P7-CHARTER-002, P7-CHARTER-006, P7-DEF-001, P7-DEF-002, P7-DEF-004. The dossiers for these are Phase 4 work and are not claimed as done.
