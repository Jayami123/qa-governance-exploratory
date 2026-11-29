Decision: CONDITIONAL - a recommendation computed from the Twenty ledgers under the readiness rule; not a release approval and not a recorded risk acceptance.
Evidence: governance/findings-index.json; products/twenty/tests.csv; governance/rtm-spine.csv
Confidence: Medium - the CONDITIONAL call follows from a suspected Medium finding (headline only) and four gated sandbox rows; Twenty has verified execution rows and no High suspected finding.
Scope: Twenty; pin: P5 closeout c2378805 (Twenty lane); the P6 lost-update case is not classified in P7; the rule is in governance/readiness-rule.md.
Last verified: 2026-11-29 12:30 Asia/Colombo

# Twenty: readiness

## Call

**CONDITIONAL** (no confirmed or High suspected finding, but headline: a mass-assignment finding on Twenty. Detail held (suspected, Medium), four gated sandbox cases and a planned RLS case leave open rows.)

The call follows the rule in [governance/readiness-rule.md](../../governance/readiness-rule.md). It is a recommendation for the owner, not a release approval.

## Counts (generated from products/twenty/tests.csv)

- covered: <!-- count: products/twenty/tests.csv outcome=covered = 10 -->
- partial: <!-- count: products/twenty/tests.csv outcome=partial = 0 -->
- uncovered: <!-- count: products/twenty/tests.csv outcome=uncovered = 2 -->
- gated: <!-- count: products/twenty/tests.csv outcome=gated = 10 -->
- named-skip: <!-- count: products/twenty/tests.csv outcome=named-skip = 0 -->

## Conditions

1. The four gated sandbox cases run in an owner-run session on a harness stack.
2. The planned RLS case is built and run, or the owner records it as a gap.
3. R-TW-LOSTUPD gets a classified test or an owner-recorded gap.

## Review trigger

A change to the mass-assignment finding's proof state, or the first owner-run Twenty sandbox session.

## Evidence used

- governance/findings-index.json (findings and their proof states)
- products/twenty/tests.csv and products/twenty/risks.csv (the rows and residual gaps)
- governance/rtm-spine.csv (the owning RTM keys and their actual states)
