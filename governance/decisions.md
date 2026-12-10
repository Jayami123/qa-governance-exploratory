Decision: The recommendations below stay open for the owner, except D-10, which the owner accepted as written on 2026-11-29; none blocks a later phase, and the builder continues on each open recommendation unless the owner changes it.
Evidence: governance/scope.csv; governance/sources.json; governance/claim-audit.md
Confidence: Medium - the recommendations follow from the ledgers read on 2026-11-29; mappings flagged below are builder inferences that the owner must confirm.
Scope: P7 governance decisions for Phases 1 to 5 and the P3 follow-up (D-17) only; nothing here is a product release call, a risk acceptance or an approval.
Last verified: 2026-12-10 08:36 Asia/Colombo

# Decisions

Every item except D-10 is recommended and awaiting owner. D-10 is recorded as owner-accepted; no other item is.

## D-01 P3 pack (recommended, awaiting owner)

The mobile suite (P3) now exists on main with Lane 0. The v2.0 plan excluded P3 until it exists. Recommendation: do not add a sixth pack in this stack. Revisit a P3 pack at P3 closeout. P3 stays excluded from the five packs with this rationale. This text is as of 2026-11-29; P3 has since closed out, and D-17 is the revisit (see D-17).

## D-02 Five DEFER rows reconciled to KEEP (recommended, awaiting owner)

P7-CHARTER-002, P7-CHARTER-006, P7-DEF-001, P7-DEF-002 and P7-DEF-004 were waiting on P5. P5 closed out, so each was recomputed from the ledger (see governance/scope.md). Recommendation: accept the KEEP dispositions. Each dossier is still open work.

## D-03 Embargo status conflict (recommended, awaiting owner)

One embargoed ID is recorded in the P5 private index as held-private, while the plan lists it with a different status. The register records it as status-conflict (governance/embargo-ids.json). Recommendation: the owner confirms one status for it.

## D-04 Embargo register coverage (recommended, awaiting owner)

The register holds the plan's section 11 IDs and the P5 private-index IDs that the ledger marks held-private. Two further P5 private-index IDs carry the status confirmed-product-bug and are not in the register. Recommendation: the owner decides whether to add them as held-private. Until then P7 does not name them anywhere.

## D-05 RTM mappings to confirm (recommended, awaiting owner)

The RTM keys in governance/rtm-spine.csv were mapped by name to P5 rows. The mappings are builder inferences. Recommendation: the owner confirms R-CAL-DAILY, R-MED-STRIPE and R-TW-BRUTE against the owner's plan. Three keys (R-CAL-OVERLAP, R-MED-OVERSELL, R-TW-LOSTUPD) have no sibling evidence by key and are recorded as no-evidence-located.

## D-06 Advisory label mapping (recorded once, awaiting owner)

The plan labels one P4 advisory with a space, which cannot be a machine ID. The mapping is recorded once, here, as an ID-and-status row, and the same ID is used everywhere else:

| P4-LIBRECHAT-ADVISORY | deferred |

One P5 alias points to a canonical label (a short code, not an ID). It is not added to governance/findings-index.json. Recommendation: the owner names a machine-readable canonical ID for it.

## D-07 Sibling evidence scope (recommended, awaiting owner)

Pins come from anonymous git reads of each sibling's main head and tags on 2026-11-29. GitHub Releases were not inventoried, and sibling Actions runs were not queried through the API. The run IDs in sources.json are the ones cited in the P5 ledger; the integrity check tests their format and membership only.

## D-09 Shared test policy (recommended, awaiting owner)

policy/test-policy.md states one shared vocabulary and rules, traced to portfolio sources. Recommendation: adopt it as the rule for the five packs. Product packs link to it and do not copy it.

## D-10 Builder-proposed risk IDs and RTM mappings (owner-accepted 2026-11-29)

The packs use one umbrella risk per pack (R-CAL-GENERAL, R-DOC-GENERAL, R-MED-GENERAL, R-TW-GENERAL) for P5 cases that no RTM key seeds. These IDs are builder-proposed and are not in the 15 RTM keys. Recommendation: the owner seeds, renames or retires them. The P5 cases mapped to R-TW-BRUTE (the two rate-limit cases) and to R-CAL-DAILY are builder inferences. The ai-agent-stack pack's eight risks (R-AI-*, one per P4 family) are also builder-proposed; the owner seeds or renames them. The owner accepted the IDs and mappings above as written on 2026-11-29; no renames. This accepts the IDs and mappings only; each risk's residual decision stays as recorded in its pack.

## D-11 P5 repository-wide scans (recommended, awaiting owner)

The P5 cases under the repository label (P5-SCAN-*) do not belong to any of the five packs. They are not in any pack's tests.csv. Recommendation: the owner assigns them, or records them as a cross-cutting gap in the readiness rule.

## D-12 AI agent stack: source-present rows, still HOLD (recommended, awaiting owner)

P4 (ai-agent-mcp-eval-suite, v1.0.0 at 8963e13) is now inventoried in governance/sources.json: its catalogue sizes are cited (102 unique l3 ids, 62 L4 e2e files) and its two cited run IDs are recorded. products/ai-agent-stack/ holds 16 source-present test rows (two per family, OAuth family excluded) and 8 builder-proposed risks. No row has an execution outcome, because no P4 run outcome was read in P7. By the readiness rule the pack stays HOLD. Recommendation: read the two cited run logs and map the cases they ran, then re-run the readiness call.

## D-13 Readiness rule and PR size (recommended, awaiting owner)

governance/readiness-rule.md states the rule the calls follow. Each call is a recommendation, not a release approval. Phase 3 stayed under the split threshold (one PR, not two), so there is no 3a/3b split.

## D-14 Phase 4 sessions are owner-run (recommended, awaiting owner)

No exploratory session has been run in this repository, and no session note has been written. Each charter in products/*/charters/ has a runbook in products/*/sessions/ for the owner to run locally on the harness. Desk-review sessions were not written, because no review in this pass met the bar of citing real, already-existing evidence for a whole session. The Phase 4 PR stays a draft until the owner's session notes land. The Phase 4 gate is partial until then.

## D-15 Owner handoffs from the claim audit (recommended, awaiting owner)

governance/claim-audit.md lists correction recommendations for the sibling READMEs, each with the method used at its pin. The handoffs are: the P1 browser-test count (state the exact count and method, 151 `test(` or 184 declarations), the P1 known-defect pins (32, not 30 confirmed runs), the P6 bug count (state the class counts and the basis), the P4 known-defect count (state 19 distinct IDs and 28 pins, with the method in governance/claim-audit.md), the harness intro's out-of-scope line for P4, and the P2 findings count (supported: 14 matrix rows, 12 proven; cite the table). The P4 job count is not a handoff: 32 is supported. P7 has not edited any sibling repository. The P3 handoffs are in D-17.

## D-16 Release tag and PDF (owner items)

Suggested tag for this stack's final commit: p7-phase5-governance (name for the owner to accept or change). The tag is not created by this stack. The quality report PDF is not built: the report is a Markdown page, and an A4 PDF needs a rendering step that is not in this repository. The owner may build it from the report with a tool already on the owner's machine.

## D-17 P3 mobile suite (recommended, awaiting owner)

Nothing in this item is owner-accepted. P3 (mobile-appium-wdio-suite) closed out on 2026-12-09 and is pinned at 4f04420, the same commit as its tag `p3-closeout`.

**(a) Pattern.** This follow-up is the revisit that D-01 asked for. Recommendation: keep P3 as a sibling suite, with a pin and a run-ID inventory in governance/sources.json, a status-and-run-ID snapshot (governance/inventory/p3-cases.csv), audit rows in governance/claim-audit.md, a row in governance/quality-gates.md, mobile clauses in policy/test-policy.md and the risk notes in governance/mobile-risk-notes.md. Do not add a sixth pack now: a pack means execution-evidence rows, a generated matrix, a readiness call and a sixth pill, and the readiness rule is written for five packs. If the maintainer wants a P3 pack later, that is a new decision here, and it also needs a readiness-rule change. The R-MOB- risk IDs are builder-proposed; the owner seeds, renames or retires them.

**(b) Status mapping.** P3's six result words are kept as they are in the snapshot. The mapping into P7's outcome words is an owner decision. The builder's proposal, not a decision: green maps to covered; green with a stated limit to partial; expected failure to a known-defect non-pass counted on its own; PARTIAL to partial; named skip to named-skip; blocked to gated. P3's "80 of 88 pass" counts the expected failures and the limited greens; the policy in policy/test-policy.md counts a known defect as a non-pass. No blended pass figure is given anywhere.

**(c) Questions for the owner from P3's evidence.** Each is a question with its facts, not a ruling. P3's closeout rules on none of them.

1. Run counting differs by lane: whole-run owner re-runs for lanes 0 to 2, counted runs of the final spec logic for lanes 3 and 4, with counted runs that differ case by case. Should P7 state one rule or keep two?
2. Finding IDs are written in two formats (`P3-OT-BUG-2`, `P3-OT-OBS-1`, `P3-OT-BUG-1` against `P3-OT-BUG-003`). P7 treats an ID as an opaque string and does not rename or alias. Should P3 normalise them, and should P7 alias?
3. `P3-AF-BUG-003` is labelled "PRODUCT BUG, accepted by the owner (6 Dec 2026)" and was written when the gate was 48 dp; P3's later OpenTodo rule logs 24 to 48 dp as an OBSERVATION, the Artefact and Bitwarden A11Y rows still assert 48 dp, and the file also covers unnamed controls. Which part does the label stand on, and which threshold applies to all three apps?
4. The status mapping in (b).
5. Disclosure: none of the P3 findings is reported upstream as P3 states it. Which, if any, should be held in the embargo register instead of being listed by ID and label? P7 has not added any.
6. Three P3 statements disagree or predate the closeout: a PR run reported by the owner after the closeout (run 48339131829, two jobs red at emulator start) is in no P3 committed file; the closeout text says "Main at 508392e" while the tag is on 4f04420; the crash rate of `P3-AF-STATE-001` is counted two ways in P3's own files, which P3 says are not reconciled. P7 cites each as stated.
7. P7's harness pin is stale (a98504f, `v0.6.14`; P3 consumes `v0.6.17`). Should it be refreshed? That is a separate change, because it moves the harness entry only.
8. P3's own open items that P7 cannot close: findings not filed upstream; the PARTIAL oracles; the blocked encrypted OpenTodo variants; the stale statements in P3 evidence files noted in its backlog; the OpenTodo readiness preflight.
9. Not proven by P7 in this pass: run conclusions and attempts were not re-checked (no API read of P3 was available), and so the main run at 4f04420 and the five owner re-runs are not re-read; "official, unmodified APKs" and "not reported upstream" are P3's statements. Also, the file-level `last_verified` in governance/sources.json was left unchanged on purpose, because the generated matrices under `products/` copy it and this change touches no `products/` file; the owner may want it updated in a change that regenerates them.

## D-08 Release tag (owner item)

The Phase 5 release tag is the owner's decision. This stack does not tag or release.
