Decision: The approval decision design lists the states the P4 suite's approval terms name, and the transitions that are not yet covered; it is a design, not coverage.
Evidence: products/ai-agent-stack/tests.csv; governance/sources.json
Confidence: Medium - the terms come from the P4 suite's own names (pending, allow-always, allowlist, timeout, pause, rejected); the transition rules were not read in P7.
Scope: the P4 approval path for the agent stack; pin: P4 v1.0.0 (8963e13); no P4 run is inventoried in P7, so nothing here is executed evidence.
Last verified: 2026-11-29 12:50 Asia/Colombo

# AI agent stack: approval decision state

This is a formal design for the approval path. The pack has no executed rows (see products/ai-agent-stack/readiness.md).

## States named by the P4 suite

- **pending**: an approval is waiting (the suite's approval store holds pending items).
- **approved**: allowed once.
- **allow-always**: allowed and added to the allowlist (the P4 config uses an allow-always setting).
- **rejected**: denied.
- **timed-out**: the approval timer ran out (the P4 config sets an approval timeout).
- **paused**: the run is paused pending approval (named in the P4 suite's approval pause terms).

## Transitions

| From | Event | To | Named by | Status |
| --- | --- | --- | --- | --- |
| (request) | tool call needing approval | pending | P4 suite terms | uncovered |
| pending | operator approves | approved | P4 suite terms | uncovered |
| pending | operator approves always | allow-always, then allowlisted | P4 allow-always setting | uncovered |
| pending | operator rejects | rejected | P4 suite terms | uncovered |
| pending | timer expires | timed-out | P4 timeout setting | uncovered |
| pending | run paused | paused | P4 pause terms | uncovered |
| allowlisted | same call again | approved without asking | P4 allowlist terms | uncovered; the suite names a bypass path to check |

## Uncovered on purpose

- Allowlist bypass: the P4 suite names an allowlist path that bypasses approval. Its safety is the open question; uncovered.
- A timed-out approval that is later approved: unknown.

Owner-run session: products/ai-agent-stack/charters/.
