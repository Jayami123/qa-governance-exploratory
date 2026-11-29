Decision: One readiness rule applies to every pack; a call is a recommendation computed from the pack's reconciled ledgers and is not a release approval or a recorded risk acceptance.
Evidence: governance/findings-index.json; governance/rtm-spine.csv; tools/build_matrix.py
Confidence: Medium - the rule is simple and stated in full here; it can misclassify a pack whose evidence is thin, which is why the review trigger is stated per pack.
Scope: the five packs (cal, documenso, medusa, twenty, ai-agent-stack) as of the P5 closeout pin (c2378805) and the P4 v1.0.0 pin (8963e13).
Last verified: 2026-11-29 12:30 Asia/Colombo

# Readiness rule

A readiness call is one of three recommendations. The rule is applied in this order, using the pack's `tests.csv`, `risks.csv` and the findings index.

1. **HOLD** if the pack has no row with `implementation_status=execution-evidence` (nothing has been executed, so there is no evidence to accept conditionally), or if any finding in the findings index for the pack is **confirmed**, or **suspected with severity High**.
2. **CONDITIONAL** if neither condition above holds, but the pack has an open row (`gated`, `planned` or `uncovered`), or a risk with no test row.
3. **PROCEED** only if there are no open rows, no open risks and no open findings. No pack reaches this step in this repository.

A call is never a release approval. Each readiness file names its conditions and review trigger, and cites the evidence it used.
