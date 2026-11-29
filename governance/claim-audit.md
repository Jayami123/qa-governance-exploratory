Decision: Of the public numbers in the six sibling READMEs, seven are supported at their pins or are positive examples, three are not reproduced or are contradicted, and each has a recommendation for its owner; no sibling repository was edited.
Evidence: governance/sources.json; governance/findings-index.json; governance/inventory/p5-cases.csv
Confidence: High for the counts that were re-derived this pass by a stated method at the pinned commit; Medium for the classification-based counts, which depend on label strings that are not clean enums; each row says which.
Scope: the six READMEs at the pins in governance/sources.json (P1 3fe2e03, P2 dd4a727, P4 8963e13, P5 c2378805, P6 8dab837, harness a98504f with tag v0.6.14); public README claims only; no product run and no sibling edit.
Last verified: 2026-11-29 13:45 Asia/Colombo

# Claim audit: public numbers in the six sibling READMEs

Each row gives the claim, the method used at the pin, what supports it, what counters it, and the recommendation for the owner. The numbers in this file are source counts recorded with their method, quoted claims, or cited source sizes; they are not P7 ledger counts and carry no count marker.

## Claims

| Claim | Where | Method at the pin | Supports | Counter-evidence | Recommendation |
| --- | --- | --- | --- | --- | --- |
| "more than 150 browser tests" | P1 README, line 7 | Count `test(`, `test.fail(` and `test.skip(` in `tests/**/*.spec.ts`, excluding `tests/unit/`, at 3fe2e03: 58 spec files, 151 `test(`, 32 `test.fail(`, 1 `test.skip(`, 184 declarations. Unit tests separately: 258 `test(` and 2 `test.skip(`. `npx playwright test --list` was not run. | 151 `test(` (and 184 with pins) is more than 150. | The seed's 161 was not reproduced at this pin. Earlier, a 409 figure in this audit mixed unit tests in; it is withdrawn. | Supported but understated. Recommendation: state the exact browser-test count with this method (151 or 184, and which). "More than 150" is true and conservative. |
| "30 product bugs confirmed in repeat runs" | P1 README, line 7 | Count `test.fail(` in the same e2e specs: 32, none in unit tests. | 32 known-defect pins exist. | 32 pins are not 30 confirmed repeat runs; no run ledger was read. | Recommendation stands: say "32 pinned known defects" unless each has repeat-run evidence, or read the run ledger and count from it. |
| "6 bugs confirmed in repeat runs" | P6 README, line 7 | `docs/findings.json` at 8dab837: 24 rows. Classified by the `label` field (exact strings): 11 rows labelled exactly `PRODUCT BUG`; 7 rows with owner-label or root-cause variants of `PRODUCT BUG` (4 + 2 + 1); 5 rows labelled suspected (3 `PRODUCT BUG (SUSPECTED)`, 1 `suspected (D40)`, 1 `suspected`); 1 row labelled `finding`. Two of the owner-label rows are private: counted, not listed. | The file has many product-bug rows. | No class equals 6. The README's practice section lists five bug bullets (lines 11 to 15) and one positive-control bullet ("stock that held up", line 16). Neither the five nor the six matches the classification above. The seed's 14 (6 flagship) was not reproduced. | Needs a better basis. Recommendation: state the count by label class above, name the basis (exact label, owner-label, or flagship subset), and align the intro with the practice section. |
| "32 CI jobs on every pull request" | P4 README, line 20 | `.github/workflows/pr.yml` at 8963e13: 31 job keys under `jobs:`; `stub` has `strategy.matrix.node: [22, 24]`, so it runs as 2 jobs; no job has a job-level `if:`. 31 − 1 + 2 = 32. | Supported. | None found. | Positive example: a claim that states its split. No change recommended. |
| "164 test scenarios" | P4 README, line 19 | 102 unique ids in `tests/l3/support/l3-cases.json` plus 62 files matching `tests/l4/**/*.e2e.ts`; 102 + 62 = 164. | Supported by those two sources. | The sum mixes two catalogue kinds (l3 case ids and l4 e2e files); the README does not say so. | Supported. Recommendation: name the two sources in the README, so the sum is checkable. |
| "20 product behaviours pinned as known defects across 5 products" | P4 README, line 11 | Not reproduced. `expectedDefect(` appears 32 times as calls in `tests/` (definitions excluded); 8 distinct `F-L4-` labels. Neither is 20, and the product count was not checked against the catalogue. | The README's mechanism (pinned defects) exists. | No count of 20 was reproduced. | Not reproduced. Recommendation: state the method (for example, the number of `expectedDefect` pins, or the number of distinct findings), and do not give a number without it. |
| "10 trials per measured case", with provider outages reported as inconclusive | P4 README, line 21 | Re-read at 8963e13: the sentence reads as quoted. | The sentence states the trial count and the outage rule. | None found. | Positive example: the claim states its basis and its failure mode. |
| "5 product findings, 1 confirmed and 4 suspected" | P5 README, line 8 | `docs/findings/ledger.json` at c2378805 (p5-closeout): five findings; statuses: 1 `confirmed-product-bug`, 4 `product-bug-suspected`. | Matches the ledger exactly. | None found. | Keep. |
| "Mobile (P3) and AI (P4) are out of scope" | Harness README, line 10 | At a98504f (tag v0.6.14): line 10 says so; a section "P4 products" starts at line 463; `p4-adapters.yml` and `p4-agent-hosts.yml` exist under `.github/workflows/`. | The consumer list (P1, P2, P5, P6). | The P4 section and the P4 workflows contradict "out of scope". | Fair. Recommendation: update the intro to match the later sections, and state P3's status separately. |
| "14 findings, 12 of them proven" | P2 README, line 7 | Count of rows in the closeout table, `docs/plans/2026-11-06-p2-closeout-docs.md` at dd4a727: 13 rows; 12 begin "proven", 1 is "intermittent". | 12 proven rows exist in the closeout table. | The table has 13 rows, not 14, and the README's 14 is not reproduced from it. | Not reproduced as stated. Recommendation: cite the closeout table and its row count, or name the other source for 14. |

## Withdrawn or superseded

- An earlier version of this audit said the P4 job count should be "31". That was wrong: the stub matrix adds a second job. The count of 32 is supported.
- An earlier version used 409 as the P1 browser-test count. That figure included unit tests. The 184 (151 `test(`) figure above is the correct e2e method.

## Notes

- Embargoed items are not named here. The P6 private rows are counted in the class totals, not listed.
- Owner follow-ups go to each owning repository. P7 did not edit any sibling repository.
