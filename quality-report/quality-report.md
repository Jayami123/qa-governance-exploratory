Decision: The portfolio's release-call strip reads HOLD for Cal and Medusa, CONDITIONAL for Documenso and Twenty, and HOLD for the AI agent stack; these are recommendations under the readiness rule, not approvals.
Evidence: governance/readiness-rule.md; products/cal/readiness.md; governance/findings-index.json; governance/inventory/p5-cases.csv
Confidence: Medium - the calls follow the rule mechanically from the ledgers; the evidence is a P5 snapshot and pointer rows, and most gated cases have not been run in P7.
Scope: five packs at the P5 closeout pin (c2378805), the P4 v1.0.0 pin (8963e13) and the P6 main pin (8dab837); no product was started and no run is claimed in P7.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Quality report

## Release-call strip (recommendations only)

| Cal | Documenso | Medusa | Twenty | AI agent stack |
| --- | --- | --- | --- | --- |
| HOLD | CONDITIONAL | HOLD | CONDITIONAL | HOLD |

Not an approval. No risk is accepted by this report. The owner records any acceptance in governance/decisions.md.

## Top risks

- **R-TW-SANDBOX (High):** a tenant crosses the sandbox boundary. Four sandbox cases are gated; an owner-run session is needed.
- **R-TW-RLS (High):** row-level security lets a user read rows outside scope. One case is planned and not built; two are gated.
- **R-MED-GENERAL (finding rated High):** a headline-only finding on Medusa customer cart routes, suspected. Detail is held by the owner.
- **R-CAL-GENERAL (finding confirmed; rated Medium):** a headline-only confirmed defect in a password-reset token. Detail is held by the owner.
- **R-MED-STRIPE (Medium):** duplicate or forged payment events may change order state. Both signed-event cases are gated.

## Covered versus not covered (generated from the matrices)

| Pack | Covered | Partial | Uncovered | Gated |
| --- | ---: | ---: | ---: | ---: |
| Cal | <!-- count: products/cal/tests.csv outcome=covered = 11 --> 11 | <!-- count: products/cal/tests.csv outcome=partial = 1 --> 1 | <!-- count: products/cal/tests.csv outcome=uncovered = 5 --> 5 | <!-- count: products/cal/tests.csv outcome=gated = 3 --> 3 |
| Documenso | <!-- count: products/documenso/tests.csv outcome=covered = 5 --> 5 | <!-- count: products/documenso/tests.csv outcome=partial = 1 --> 1 | <!-- count: products/documenso/tests.csv outcome=uncovered = 3 --> 3 | <!-- count: products/documenso/tests.csv outcome=gated = 1 --> 1 |
| Medusa | <!-- count: products/medusa/tests.csv outcome=covered = 7 --> 7 | 0 | <!-- count: products/medusa/tests.csv outcome=uncovered = 2 --> 2 | <!-- count: products/medusa/tests.csv outcome=gated = 3 --> 3 |
| Twenty | <!-- count: products/twenty/tests.csv outcome=covered = 10 --> 10 | 0 | <!-- count: products/twenty/tests.csv outcome=uncovered = 2 --> 2 | <!-- count: products/twenty/tests.csv outcome=gated = 10 --> 10 |
| AI agent stack | 0 | 0 | 0 | 0 |

Each outcome is its own count; no blended percentage is shown. The AI agent stack has no rows: its P4 lanes are not yet mapped to case IDs, so nothing is counted as covered.

## Key numbers and their sources

- P5 public cases in the snapshot: <!-- count: governance/inventory/p5-cases.csv ledger_status=verified = 36 --> 36 verified, <!-- count: governance/inventory/p5-cases.csv ledger_status=gated = 17 --> 17 gated, <!-- count: governance/inventory/p5-cases.csv ledger_status=planned = 8 --> 8 planned ([inventory](../governance/inventory.md)).
- Findings in the index: five P5 findings (one confirmed, four suspected), of which three headlines are held ([findings index](../governance/findings-index.json)).
- Plan IDs carried: 27 CSV rows plus one held row ([scope](../governance/scope.md)).
- Sibling claims audited: the six READMEs ([claim audit](../governance/claim-audit.md)).

## What would change the call

- **Cal to CONDITIONAL or PROCEED:** the confirmed defect is triaged and its upstream state recorded; the suspected webhook findings are confirmed or refuted; the gated CSV cases run in an owner session.
- **Documenso to PROCEED:** the gated RBAC case runs; the upload 500 is root-caused (rca/doc-up-500.md) and re-run; the rate-limit window-reset edge is covered.
- **Medusa to CONDITIONAL:** the High suspected finding is confirmed or refuted with an upstream state; a race case for overselling is located or the gap is accepted by the owner.
- **Twenty to PROCEED:** the four sandbox cases and the planned RLS case run and pass; the lost-update risk gets a classified test.
- **AI agent stack to CONDITIONAL:** P4 run IDs are inventoried and lanes mapped to case IDs; the approval path is covered by an owner session.

The call also changes if a sibling run changes a row's state; the readiness file for each pack names its review trigger.
