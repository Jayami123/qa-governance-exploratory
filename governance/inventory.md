Decision: The P5 and P3 case lists are snapshotted here, with status and run ID only, so that evidence references resolve offline; the snapshots hold no titles, no mechanisms, no finding text and no held detail.
Evidence: governance/inventory/p5-cases.csv; ledger:governance/inventory/p3-cases.csv#P3-OT-SMOKE-001; governance/sources.json
Confidence: High - each snapshot was read by hand from the sibling ledger at its pin; the status and run ID are copied, and the count markers are checked against the CSVs.
Scope: the P5 pipeline's public case list at p5-closeout (c2378805) and the P3 closeout table at p3-closeout (4f04420); not the P5 private index; no P3 finding text; no other sibling snapshot exists.
Last verified: 2026-12-10 08:32 Asia/Colombo

# Inventory snapshots: P5 and P3 cases

## P5 cases

`governance/inventory/p5-cases.csv` holds one row per P5 case in the public ledger at the pinned commit. Columns: `case_id`, `product`, `ledger_status`, `run_id` (the verification or evidence run ID the ledger records, empty when there is none).

Exclusions, on purpose:

- No titles, file paths or mechanisms. Those stay in the owner's ledger.
- Headline-only items appear with their ID and status only.
- No private-index entry appears here. Embargoed IDs are never written in a CSV (see governance/embargo-ids.json).

The snapshot was taken by hand from the ledger on 2026-11-29; it is a snapshot, so a later ledger change needs a new snapshot and a new pin.

## Counts (generated from the snapshot)

- Verified cases: <!-- count: governance/inventory/p5-cases.csv ledger_status=verified = 36 -->
- Planned cases: <!-- count: governance/inventory/p5-cases.csv ledger_status=planned = 8 -->
- Gated cases: <!-- count: governance/inventory/p5-cases.csv ledger_status=gated = 17 -->
- Alias cases (not separate rows in any pack): <!-- count: governance/inventory/p5-cases.csv ledger_status=alias = 8 -->
- Confirmed-product-bug cases: <!-- count: governance/inventory/p5-cases.csv ledger_status=confirmed-product-bug = 1 -->
- Dropped cases: <!-- count: governance/inventory/p5-cases.csv ledger_status=dropped = 2 -->

## P3 cases

`governance/inventory/p3-cases.csv` holds one row per case row of the closeout table in the P3 mobile suite (`docs/evidence/p3-closeout.md` in `mobile-appium-wdio-suite`) at the pinned commit 4f04420 (main, and the annotated tag `p3-closeout` peels to the same commit). Columns: `case_id` (exactly P3's ID), `app` (`opentodo`, `artefact`, `bitwarden` or `elementx`), `ledger_status` and `run_id`.

- `ledger_status` maps P3's own result word one to one: `green` (green), `green-limit` (green with a stated limit), `expected-failure` (green as the expected failure of a labelled bug or finding), `partial` (PARTIAL), `named-skip` (skipped by name) and `blocked` (blocked). The mapping into P7's outcome words is not made here; it is an owner question in D-17.
- `run_id` is the last counted run ID the closeout lists for that row, and is empty when the row says none. Runs named as red, void, discovery, observation or merged-head runs are not taken.
- No titles, file paths or mechanisms, and no finding text. A P3 finding appears elsewhere in P7 only as its ID, label and upstream status; no P3 finding is in the embargo register or the findings index.
- The snapshot was taken by hand from the closeout table on 2026-12-10; a later P3 change needs a new snapshot and a new pin. P7 did not run or re-run any P3 test.

The closeout's own word for a pass ("80 of 88") includes the expected failures and the limited greens. P7's policy counts a known defect as a non-pass; the two readings are kept apart in governance/claim-audit.md.

### Counts by status (generated from the P3 snapshot)

- Green: <!-- count: governance/inventory/p3-cases.csv ledger_status=green = 57 -->
- Green with a stated limit: <!-- count: governance/inventory/p3-cases.csv ledger_status=green-limit = 10 -->
- Expected failure of a labelled bug or finding: <!-- count: governance/inventory/p3-cases.csv ledger_status=expected-failure = 13 -->
- Partial: <!-- count: governance/inventory/p3-cases.csv ledger_status=partial = 6 -->
- Named skip: <!-- count: governance/inventory/p3-cases.csv ledger_status=named-skip = 1 -->
- Blocked: <!-- count: governance/inventory/p3-cases.csv ledger_status=blocked = 1 -->

### Counts by app (generated from the P3 snapshot)

- OpenTodo: <!-- count: governance/inventory/p3-cases.csv app=opentodo = 36 -->
- Artefact: <!-- count: governance/inventory/p3-cases.csv app=artefact = 25 -->
- Bitwarden: <!-- count: governance/inventory/p3-cases.csv app=bitwarden = 26 -->
- Element X: <!-- count: governance/inventory/p3-cases.csv app=elementx = 1 -->
