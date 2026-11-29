Decision: HOLD - the pack has no row with execution evidence, because the sampled cases are source-present and no P4 run outcome was read in P7.
Evidence: products/ai-agent-stack/tests.csv; products/ai-agent-stack/risks.csv; governance/sources.json; governance/readiness-rule.md
Confidence: Low - HOLD follows from zero execution-evidence rows, not from a failed check; the two cited runs exist, but their logs were not read in P7, so this call should be revisited once they are.
Scope: P4 v1.0.0 (8963e13); the 16 sampled rows and 8 builder-proposed risks; not a release approval and not a risk acceptance.
Last verified: 2026-11-29 13:30 Asia/Colombo

# AI agent stack: readiness

## Call

**HOLD** (no row with execution evidence). Under the rule in [governance/readiness-rule.md](../../governance/readiness-rule.md), rule 1 applies: a pack with no execution-evidence row is HOLD. The pack is not HOLD because it is empty: it now has 16 source-present rows and 8 risks.

## Counts (generated from products/ai-agent-stack/tests.csv)

- covered: <!-- count: products/ai-agent-stack/tests.csv outcome=covered = 0 -->
- partial: <!-- count: products/ai-agent-stack/tests.csv outcome=partial = 0 -->
- uncovered: <!-- count: products/ai-agent-stack/tests.csv outcome=uncovered = 16 -->
- gated: <!-- count: products/ai-agent-stack/tests.csv outcome=gated = 0 -->
- named-skip: <!-- count: products/ai-agent-stack/tests.csv outcome=named-skip = 0 -->

## Conditions to move off HOLD

1. Read the job log of each cited run (governance/sources.json) and map the catalogue cases it actually ran to rows with the run as evidence.
2. For any family whose risk has no executed row, the owner records a gap or runs the owner-run approval-path session.
3. Done (D-10, governance/decisions.md): the owner accepted the builder-proposed risk IDs and mappings as written on 2026-11-29. This accepts the IDs and mappings, not the risks' residual decisions. The call stays HOLD, because no execution outcome exists yet (D-12).

## Review trigger

A P4 run outcome is read for any sampled case, or a new P4 run is inventoried with a case mapping.

## Evidence used

- products/ai-agent-stack/tests.csv and risks.csv (the rows and their residual gaps)
- governance/sources.json (the P4 pin, the cited runs and the catalogue sizes)
- governance/readiness-rule.md (the rule applied)
