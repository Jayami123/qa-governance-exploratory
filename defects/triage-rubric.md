Decision: Triage each defect on four separate axes (proof, impact, upstream, disclosure) and never fold them into one score.
Evidence: policy/test-policy.md; defects/TEMPLATE.md
Confidence: Medium - the rubric is a documented convention; the owner may change the axes.
Scope: P7 triage of cited defects; it does not set release priority.
Last verified: 2026-11-29 12:15 Asia/Colombo

# Triage rubric

Rate each axis separately. Do not average them.

## Proof

- confirmed: an execution run shows the defect and a second evidence item agrees.
- suspected: an execution run shows a failing or anomalous result, not yet confirmed.
- verified-control: a run shows the behaviour is correct (a control, not a defect).
- gated or not-built: the check cannot run or does not exist yet. These are never proof.
- pointer-only: a file or name was located; nothing was run or read in depth.

## Impact

Copy the impact as the source recorded it (for example `severity` in the P5 ledger). Where the source gives no severity, write "not recorded". Do not invent one.

## Upstream

not-recorded, not-filed, filed or held. A held item is not described in public text.

## Disclosure

public, headline-only (permitted wording only), held-private, deferred, status-conflict or embargoed. Only public items carry a title.

## Decision

recommended, awaiting owner or owner-accepted. The builder records recommended; only the owner records owner-accepted.
