Decision: HOLD - a recommendation computed from the AI agent stack (P4) ledgers under the readiness rule; not a release approval and not a recorded risk acceptance.
Evidence: products/ai-agent-stack/tests.csv; governance/sources.json
Confidence: Medium - the rule is mechanical, but the evidence is the P5 snapshot and pointer rows; a pack with no execution evidence gets HOLD by rule, not by judgement.
Scope: AI agent stack (P4); pin: P4 v1.0.0 (8963e13 in ai-agent-mcp-eval-suite); no P4 run is inventoried in P7; the rule is in governance/readiness-rule.md.
Last verified: 2026-11-29 12:30 Asia/Colombo

# AI agent stack (P4): readiness

## Call

**HOLD** (the pack has no row with execution evidence: P4's lanes are source-present, and no P4 run ID or ledger row is inventoried in P7. Insufficient evidence is a valid answer.)

The call follows the rule in [governance/readiness-rule.md](../../governance/readiness-rule.md). It is a recommendation for the owner, not a release approval.

## Counts (generated from products/ai-agent-stack/tests.csv)

- covered: <!-- count: products/ai-agent-stack/tests.csv outcome=covered = 0 -->
- partial: <!-- count: products/ai-agent-stack/tests.csv outcome=partial = 0 -->
- uncovered: <!-- count: products/ai-agent-stack/tests.csv outcome=uncovered = 0 -->
- gated: <!-- count: products/ai-agent-stack/tests.csv outcome=gated = 0 -->
- named-skip: <!-- count: products/ai-agent-stack/tests.csv outcome=named-skip = 0 -->

## Conditions

1. P4 run IDs for the pr.yml lanes are inventoried in governance/sources.json, and each lane is mapped to a case ID.
2. The approval decision state is designed (products/ai-agent-stack/formal-design/, Phase 4) and its uncovered transitions are listed.
3. An owner-run session covers the approval path on a harness stack.

## Review trigger

A P4 run is inventoried, or the owner seeds the AI risks in the RTM spine.

## Evidence used

- governance/findings-index.json (findings and their proof states)
- products/ai-agent-stack/tests.csv and products/ai-agent-stack/risks.csv (the rows and residual gaps)
- governance/rtm-spine.csv (the owning RTM keys and their actual states)
