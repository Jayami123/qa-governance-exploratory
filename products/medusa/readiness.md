Decision: HOLD - a recommendation computed from the Medusa ledgers under the readiness rule; not a release approval and not a recorded risk acceptance.
Evidence: governance/findings-index.json; products/medusa/tests.csv; governance/rtm-spine.csv
Confidence: Medium - the rule is mechanical, but the evidence is the P5 snapshot and pointer rows; a pack with no execution evidence gets HOLD by rule, not by judgement.
Scope: Medusa; pin: P5 closeout c2378805 (Medusa lane); the canonical P2 signed-event ID is pointer-only in P7; the rule is in governance/readiness-rule.md.
Last verified: 2026-11-29 12:30 Asia/Colombo

# Medusa: readiness

## Call

**HOLD** (headline: an authorization finding on Medusa customer cart routes. Detail held (suspected, High)..)

The call follows the rule in [governance/readiness-rule.md](../../governance/readiness-rule.md). It is a recommendation for the owner, not a release approval.

## Counts (generated from products/medusa/tests.csv)

- covered: <!-- count: products/medusa/tests.csv outcome=covered = 7 -->
- partial: <!-- count: products/medusa/tests.csv outcome=partial = 0 -->
- uncovered: <!-- count: products/medusa/tests.csv outcome=uncovered = 2 -->
- gated: <!-- count: products/medusa/tests.csv outcome=gated = 3 -->
- named-skip: <!-- count: products/medusa/tests.csv outcome=named-skip = 0 -->

## Conditions

1. The High suspected finding is confirmed or refuted by the owner, with a recorded upstream state.
2. R-MED-OVERSELL gets a mapped test or an owner-recorded gap (no evidence was located by key).
3. The gated signed-event cases run in an owner-run session.

## Review trigger

Any change to the High suspected finding's proof state, or a located race case for overselling.

## Evidence used

- governance/findings-index.json (findings and their proof states)
- products/medusa/tests.csv and products/medusa/risks.csv (the rows and residual gaps)
- governance/rtm-spine.csv (the owning RTM keys and their actual states)
