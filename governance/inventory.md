Decision: The P5 case list is snapshotted here, with status and run ID only, so that evidence references resolve offline; the snapshot holds no titles, no mechanisms and no held detail.
Evidence: governance/inventory/p5-cases.csv; governance/sources.json; https://github.com/Jayami123/appsec-devsecops-pipeline/actions/runs/42996226683
Confidence: High - the snapshot was read from the P5 ledger at its pin; the status and run ID are copied, and the count markers are checked against the CSV.
Scope: the P5 pipeline's public case list at p5-closeout (c2378805); not the private index; no other sibling snapshot exists yet.
Last verified: 2026-11-29 12:30 Asia/Colombo

# Inventory snapshot: P5 cases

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
