Decision: Five sibling README claims are supported or positive, and six are not reproduced or contradicted by the pinned sources; each gets a correction recommendation for the owner, and no sibling repository was edited.
Evidence: governance/sources.json; governance/findings-index.json; governance/inventory/p5-cases.csv
Confidence: Medium - the counts were made by grep or JSON reads at the pins in governance/sources.json and are method-stated per row; a count made with a different method may differ.
Scope: the six READMEs at their pins (P1 3fe2e03, P2 dd4a727, P4 8963e13, P5 c237880, P6 8dab837, harness a98504f); public README claims only; no product run.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Claim audit: public numbers in the six sibling READMEs

Each row gives the claim, the method P7 used, what supports it, what counters it, and the recommendation for the owner. The numbers in this table are sibling claims or source counts recorded with their method; they are not P7 counts and carry no count marker.

## Claims

| Claim | Repo, line | Method and source | Supports | Counter-evidence | Freshness | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| "more than 150 browser tests" | P1 README, line 7 | grep of test( declarations under tests/ at the pin (includes unit tests); 409 declarations; 32 test.fail declarations | 409 is more than 150 | The figure understates the grep count and mixes unit tests with browser tests; the seed's 161 figure was not reproduced | pin 3fe2e03 | State the exact browser-test count, with its method |
| "30 product bugs confirmed in repeat runs" | P1 README, line 7 | the same grep: 32 test.fail declarations (a known-defect pin, not a run count) | the pins exist | 32 declarations do not equal 30 confirmed repeat runs; no run ledger in P1 was read in P7 | pin 3fe2e03 | Recompute from the run ledger; say "pinned known defects" unless each has repeat-run evidence |
| "14 findings, 12 of them proven" | P2 README, line 7 | not reproduced in P7; the closeout table (docs/plans/2026-11-06-p2-closeout-docs.md) lists proven rows | the closeout table has proven rows | no full count was made in P7 | pin dd4a727 | Cite the closeout table as the source with its row count |
| "6 bugs confirmed in repeat runs" | P6 README, line 7 | docs/findings.json at 8dab837: 24 rows; 10 rows labelled product bug, 3 of them marked suspected | the findings file has product-bug rows | 10 labelled rows do not equal 6; the seed's 14 confirmed (6 flagship) was not reproduced | pin 8dab837 | Recount and state the basis (confirmed, labelled, or flagship); the README and the file disagree now |
| "164 test scenarios" | P4 README, line 14 | not reproduced in P7 | none reproduced | none recorded | pin 8963e13 | State the scenario-count method |
| "32 CI jobs on every pull request" | P4 README, line 15 | .github/workflows/pr.yml at 8963e13: 31 job keys under jobs: | the workflow is pull_request-triggered | 31 keys, not 32 | pin 8963e13 | Correct to the number of job keys, or explain the 32nd (a called job) |
| "20 product behaviours pinned as known defects across 5 products" | P4 README, line 11 | not reproduced in P7 | the README names the mechanism | no count made | pin 8963e13 | State the count method (expectedDefect or test.fail pins) |
| "10 trials per measured case" | P4 README, line 21 | not re-read in P7; the seed records the narrowing on 22 Nov (PR #37 and #38) | the claim states its basis | none found | pin 8963e13 | Positive example: the claim was narrowed, and says what happens on a provider outage (inconclusive, not a pass) |
| "5 product findings, 1 confirmed and 4 suspected" | P5 README, line 8 | docs/findings/ledger.json at c237880: five findings; statuses: one confirmed-product-bug, four product-bug-suspected | matches the ledger | none | pin c237880 | None; the README also says further entries are held, which is an accurate disclosure |
| "Mobile (P3) and AI (P4) are out of scope" | harness README, line 10 | the harness README at a98504f also documents P4 products (a P4 products section) and has p4-adapters.yml and p4-agent-hosts.yml workflows | the README's consumer list (P1, P2, P5, P6) | the P4 section and P4 workflows contradict "out of scope" | pin a98504f (v0.6.14) | Update the intro: P4 is documented and has workflows; P3 status to be stated |

## Notes

- The P5 README's count (five findings) is the only count in this set that P7 reproduced exactly from the owner's ledger. It is also the one that P7 reads for the readiness calls (governance/findings-index.json).
- Embargoed items are not named in this audit. The P6 rows labelled product bug are counted, not listed.
- Owner follow-ups go to each owning repository. P7 did not edit any sibling repository.
