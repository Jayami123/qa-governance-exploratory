Decision: The portfolio's release-call strip reads HOLD for Cal, Medusa and the AI agent stack, and CONDITIONAL for Documenso and Twenty; these are recommendations under the readiness rule, not approvals.
Evidence: governance/readiness-rule.md; products/cal/readiness.md; governance/findings-index.json; governance/inventory/p5-cases.csv
Confidence: Medium - the calls follow mechanically from the ledgers; most gated rows have not been run in P7, and the AI pack's rows are source-present, with no P4 run outcome read.
Scope: five packs at the pins in governance/sources.json (P5 c2378805, P4 8963e13, P6 8dab837), and the P3 mobile suite at p3-closeout (4f04420) as a sibling suite that is not a pack; no product was started and no run outcome is claimed in P7.
Last verified: 2026-12-10 08:49 Asia/Colombo

# Quality report

## Release-call strip (recommendations, each linked to its readiness file)

| Cal | Documenso | Medusa | Twenty | AI agent stack |
| --- | --- | --- | --- | --- |
| [HOLD](../products/cal/readiness.md) | [CONDITIONAL](../products/documenso/readiness.md) | [HOLD](../products/medusa/readiness.md) | [CONDITIONAL](../products/twenty/readiness.md) | [HOLD](../products/ai-agent-stack/readiness.md) |

Not an approval. No risk is accepted by this report; any acceptance is recorded by the owner in governance/decisions.md.

## Top risks

- **R-TW-SANDBOX (impact high):** a tenant crosses the sandbox boundary. Four sandbox cases are gated; an owner-run session is needed.
- **R-TW-RLS (impact high):** row-level security lets a user read rows outside scope. One case is planned and not built; two are gated.
- **R-MED-GENERAL (finding suspected, rated High):** a headline-only finding on Medusa customer cart routes. Detail is held by the owner.
- **R-CAL-GENERAL (finding confirmed, rated Medium):** a headline-only confirmed defect in a password-reset token. Detail is held by the owner.
- **R-MED-STRIPE (impact medium to high):** duplicate or forged payment events may change order state. Both signed-event cases are gated.

## Covered versus not covered (generated from the matrices)

Each outcome is its own count; no blended percentage is shown. The named-skip column is plan §10's outcome; every pack has none.

| Pack | Covered | Partial | Uncovered | Gated | Named-skip |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cal | <!-- count: products/cal/tests.csv outcome=covered = 11 --> 11 | <!-- count: products/cal/tests.csv outcome=partial = 1 --> 1 | <!-- count: products/cal/tests.csv outcome=uncovered = 5 --> 5 | <!-- count: products/cal/tests.csv outcome=gated = 3 --> 3 | <!-- count: products/cal/tests.csv outcome=named-skip = 0 --> 0 |
| Documenso | <!-- count: products/documenso/tests.csv outcome=covered = 5 --> 5 | <!-- count: products/documenso/tests.csv outcome=partial = 1 --> 1 | <!-- count: products/documenso/tests.csv outcome=uncovered = 3 --> 3 | <!-- count: products/documenso/tests.csv outcome=gated = 1 --> 1 | <!-- count: products/documenso/tests.csv outcome=named-skip = 0 --> 0 |
| Medusa | <!-- count: products/medusa/tests.csv outcome=covered = 7 --> 7 | <!-- count: products/medusa/tests.csv outcome=partial = 0 --> 0 | <!-- count: products/medusa/tests.csv outcome=uncovered = 2 --> 2 | <!-- count: products/medusa/tests.csv outcome=gated = 3 --> 3 | <!-- count: products/medusa/tests.csv outcome=named-skip = 0 --> 0 |
| Twenty | <!-- count: products/twenty/tests.csv outcome=covered = 10 --> 10 | <!-- count: products/twenty/tests.csv outcome=partial = 0 --> 0 | <!-- count: products/twenty/tests.csv outcome=uncovered = 2 --> 2 | <!-- count: products/twenty/tests.csv outcome=gated = 10 --> 10 | <!-- count: products/twenty/tests.csv outcome=named-skip = 0 --> 0 |
| AI agent stack | <!-- count: products/ai-agent-stack/tests.csv outcome=covered = 0 --> 0 | <!-- count: products/ai-agent-stack/tests.csv outcome=partial = 0 --> 0 | <!-- count: products/ai-agent-stack/tests.csv outcome=uncovered = 16 --> 16 | <!-- count: products/ai-agent-stack/tests.csv outcome=gated = 0 --> 0 | <!-- count: products/ai-agent-stack/tests.csv outcome=named-skip = 0 --> 0 |

The AI agent stack's 16 uncovered rows are source-present cases from P4's catalogue; none has an execution outcome read in P7.

## Key numbers and their sources

- P5 public cases in the snapshot: <!-- count: governance/inventory/p5-cases.csv ledger_status=verified = 36 --> 36 verified, <!-- count: governance/inventory/p5-cases.csv ledger_status=gated = 17 --> 17 gated, <!-- count: governance/inventory/p5-cases.csv ledger_status=planned = 8 --> 8 planned ([inventory](../governance/inventory.md)).
- P3 mobile suite (a sibling suite, not a pack; no call, no pill) in the snapshot: <!-- count: governance/inventory/p3-cases.csv ledger_status=green = 57 --> 57 green, <!-- count: governance/inventory/p3-cases.csv ledger_status=green-limit = 10 --> 10 green with a stated limit, <!-- count: governance/inventory/p3-cases.csv ledger_status=expected-failure = 13 --> 13 expected failures of labelled bugs or findings ([inventory](../governance/inventory.md)).
- P3 non-green rows: <!-- count: governance/inventory/p3-cases.csv ledger_status=partial = 6 --> 6 partial, <!-- count: governance/inventory/p3-cases.csv ledger_status=named-skip = 1 --> 1 named skip, <!-- count: governance/inventory/p3-cases.csv ledger_status=blocked = 1 --> 1 blocked. P3's own pass count includes the expected failures and is P3's claim only; P7 reports them as known defects, a visible non-pass (D-17) ([mobile risk notes](../governance/mobile-risk-notes.md)).
- Findings in the index: five P5 findings (one confirmed, four suspected), three of them headline-only ([findings index](../governance/findings-index.json)).
- Plan IDs carried: 27 CSV rows plus one held row ([scope](../governance/scope.md)).
- Sibling claims audited: the seven READMEs ([claim audit](../governance/claim-audit.md)).
- P4 catalogue cited in governance/sources.json: 102 l3 ids plus 62 l4 e2e files (cited sources).

## What would change the call

- **Cal to CONDITIONAL:** the confirmed defect is triaged and its upstream state recorded; the suspected webhook findings are confirmed or refuted; the gated CSV cases run in an owner session.
- **Documenso to PROCEED:** the gated RBAC case runs; the upload 500 is root-caused (rca/doc-up-500.md) and re-run; the rate-limit window-reset edge is covered.
- **Medusa to CONDITIONAL:** the High suspected finding is confirmed or refuted with an upstream state; a race case for overselling is located or the gap is accepted by the owner.
- **Twenty to PROCEED:** the four sandbox cases and the planned RLS case run and pass; the lost-update risk gets a classified test.
- **AI agent stack to CONDITIONAL:** the two cited P4 run logs are read and the cases they ran are mapped to execution rows.

The call also changes if a sibling run changes a row's state; each readiness file names its review trigger.
