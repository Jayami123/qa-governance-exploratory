Decision: This charter aims one owner-run exploratory session at one named uncertainty; it records what to look for and what would settle it, and it makes no claim that the session has run.
Evidence: products/cal/readiness.md; governance/decisions.md; products/cal/formal-design/ep-bva-slots-dst-tz.md
Confidence: Medium - the uncertainty is named from the pack's readiness conditions; the oracle is stated from the design, and the product's own answer is unknown until the session.
Scope: cal pack; harness v0.6.14 (tag); Cal product version: record at the session; time box at most 90 minutes; owner-run on the harness stack, not in P7 CI.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Charter: Cal: slot time across timezones, DST and non-hour offsets

- Risk: R-CAL-TZ (pointer-only in the RTM spine)
- Uncertainty: How Cal creates, stores and displays a slot in a DST gap, a DST overlap, and a non-hour offset (Asia/Kathmandu +05:45, Asia/Colombo +05:30).
- Design it draws on: [ep-bva-slots-dst-tz.md](../../../products/cal/formal-design/ep-bva-slots-dst-tz.md)
- Oracle: The partitions and boundaries in the formal design; the stored instant must equal local time minus the offset, and a gap must be refused or moved visibly, never silently.
- Method: owner-run exploratory session; notes follow sessions/TEMPLATE.md.
- Runbook: [RUNBOOK](../sessions/RUNBOOK-charter-cal-tz-dst.md)
- Status: **not run**. No session note exists for this charter. The result is recorded only when the owner drops the notes in products/cal/sessions/.
