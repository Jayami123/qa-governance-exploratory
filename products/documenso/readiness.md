Decision: CONDITIONAL - a recommendation computed from the Documenso ledgers under the readiness rule; not a release approval and not a recorded risk acceptance.
Evidence: governance/findings-index.json; products/documenso/tests.csv; governance/rtm-spine.csv
Confidence: Medium - the CONDITIONAL call follows from open gated and pointer-only rows; Documenso has verified execution rows and no confirmed or suspected finding in the index.
Scope: Documenso; pin: P5 closeout c2378805 (Documenso lane); P2 and P6 canonical IDs are pointer-only in P7; the rule is in governance/readiness-rule.md.
Last verified: 2026-11-29 12:30 Asia/Colombo

# Documenso: readiness

## Call

**CONDITIONAL** (no confirmed or suspected finding, but a gated RBAC case, a partial rate-limit alias and pointer-only upload, seal and webhook evidence leave open rows.)

The call follows the rule in [governance/readiness-rule.md](../../governance/readiness-rule.md). It is a recommendation for the owner, not a release approval.

## Counts (generated from products/documenso/tests.csv)

- covered: <!-- count: products/documenso/tests.csv outcome=covered = 5 -->
- partial: <!-- count: products/documenso/tests.csv outcome=partial = 1 -->
- uncovered: <!-- count: products/documenso/tests.csv outcome=uncovered = 3 -->
- gated: <!-- count: products/documenso/tests.csv outcome=gated = 1 -->
- named-skip: <!-- count: products/documenso/tests.csv outcome=named-skip = 0 -->

## Conditions

1. The gated RBAC case runs in an owner-run session.
2. The upload 500 root cause is written up (rca/doc-up-500.md) and the P2 upload contract is re-run in an owner session.
3. The window-reset edge of the rate limit is covered by a run, or the owner records it as an accepted gap.

## Review trigger

A P2 or P6 run that changes the upload, seal or rate-limit result, or the first owner-run Documenso session.

## Evidence used

- governance/findings-index.json (findings and their proof states)
- products/documenso/tests.csv and products/documenso/risks.csv (the rows and residual gaps)
- governance/rtm-spine.csv (the owning RTM keys and their actual states)
