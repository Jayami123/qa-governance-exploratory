Decision: HOLD - a recommendation computed from the Cal ledgers under the readiness rule; not a release approval and not a recorded risk acceptance.
Evidence: governance/findings-index.json; products/cal/tests.csv; governance/inventory/p5-cases.csv
Confidence: Medium - the HOLD follows from a confirmed finding in the findings index (a rule match on the ledger), not from missing evidence; Cal has verified execution rows, and the gated CSV rows are not run in P7.
Scope: Cal; pin: P5 closeout c2378805 (Cal lane in appsec-devsecops-pipeline); Cal's own product pin is not recorded in P7; the rule is in governance/readiness-rule.md.
Last verified: 2026-11-29 12:30 Asia/Colombo

# Cal: readiness

## Call

**HOLD** (headline: A confirmed concurrency defect in a password-reset token. Detail is held by the owner. and two suspected webhook findings (Medium and Low).)

The call follows the rule in [governance/readiness-rule.md](../../governance/readiness-rule.md). It is a recommendation for the owner, not a release approval.

## Counts (generated from products/cal/tests.csv)

- covered: <!-- count: products/cal/tests.csv outcome=covered = 11 -->
- partial: <!-- count: products/cal/tests.csv outcome=partial = 1 -->
- uncovered: <!-- count: products/cal/tests.csv outcome=uncovered = 5 -->
- gated: <!-- count: products/cal/tests.csv outcome=gated = 3 -->
- named-skip: <!-- count: products/cal/tests.csv outcome=named-skip = 0 -->

## Conditions

1. The confirmed defect is triaged through the defect template, and its upstream state is recorded by the owner.
2. The two suspected webhook findings are confirmed or refuted, or the owner records a risk acceptance.
3. The gated CSV cases run in an owner-run session on a harness stack.

## Review trigger

Any change to a Cal finding's proof state, or the first owner-run session on the Cal stack.

## Evidence used

- governance/findings-index.json (findings and their proof states)
- products/cal/tests.csv and products/cal/risks.csv (the rows and residual gaps)
- governance/rtm-spine.csv (the owning RTM keys and their actual states)
