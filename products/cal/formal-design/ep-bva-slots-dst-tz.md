Decision: The Cal slot-time design partitions local times by offset class and DST transition and names every boundary; it is a design, and no cell has been executed.
Evidence: products/cal/risks.csv; products/cal/tests.csv; governance/sources.json
Confidence: Medium - the partitions follow the time-zone rules the design names; the Cal product's own handling of gaps and overlaps was not read in P7, so each cell is a question for the owner session.
Scope: Cal slot creation and display for the time-zone classes named here; the pin is the P1 main (3fe2e03) observation file; no product stack was started.
Last verified: 2026-11-29 12:50 Asia/Colombo

# Cal: equivalence partitions and boundary values for slots across time zones and DST

This is a formal design for risk R-CAL-TZ. It says what must be tested. It is not coverage: every cell below is **uncovered** until an owner-run session executes it (see products/cal/sessions/).

## Dimensions

- **Offset class.** Whole-hour offsets (UTC, Asia/Colombo +05:30 is not whole-hour), and non-hour offsets: Asia/Colombo +05:30, Asia/Kathmandu +05:45 (a 45-minute offset), Pacific/Chatham +12:45 standard (+13:45 in DST).
- **Transition kind.** None; spring-forward gap (a local time that does not exist); fall-back overlap (a local time that occurs twice).
- **Position.** Inside the day, at local midnight, and across midnight.

## Partitions (design)

| Partition | Example input (local, zone) | Expected property (oracle) | Status |
| --- | --- | --- | --- |
| P-valid-whole | 09:00, UTC | stored UTC equals local minus offset; display equals input | uncovered |
| P-valid-half-hour | 09:00, Asia/Colombo | stored UTC is 03:30Z; display equals input | uncovered |
| P-valid-45-min | 09:00, Asia/Kathmandu | stored UTC is 03:15Z; display equals input | uncovered |
| P-gap | 02:30 on a spring-forward date, a DST zone | the product refuses or moves the slot, and says which; no silent shift | uncovered (behaviour not read in P7) |
| P-overlap | 01:30 on a fall-back date, a DST zone | one of the two instants is chosen and shown; it is stable across reloads | uncovered |
| P-midnight-cross | 23:30 start, 60-minute length, local date change | the slot is one instant; the date shown is the local start date | uncovered |

## Boundary values

| Boundary | Values to try | Purpose | Status |
| --- | --- | --- | --- |
| Gap start and end | 01:59, 02:00, 02:59, 03:00 on a spring-forward date | the first and last instants on each side of the gap | uncovered |
| Overlap start and end | 01:59, 02:00, 02:59, 03:00 on a fall-back date | which instant is picked at each edge | uncovered |
| Day edge | 00:00 and 23:59 local | date rollover | uncovered |
| Offset edge | Kathmandu +05:45 and Colombo +05:30 at a DST-free date | non-hour offsets are not rounded | uncovered |

## Transitions the design expects but does not decide

- Create a slot in a gap: refused, moved, or stored as entered. The design names the three answers; the product's answer is **unknown** until the session.
- Edit a slot across a DST boundary: the stored instant must not change unless the owner edits it.

## Link to the register

R-CAL-TZ is in the RTM spine as pointer-only (governance/rtm-spine.csv). There is no cal tests.csv row for these partitions yet. The owner session in products/cal/sessions/ is the way to create rows, with ledger or run evidence.
