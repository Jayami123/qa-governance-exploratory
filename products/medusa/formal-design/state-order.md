Decision: The Medusa order state design lists the states and transitions the P5 and P6 case names imply, and marks the rest as unknown; it is a design, not coverage.
Evidence: products/medusa/tests.csv; governance/rtm-spine.csv; governance/sources.json
Confidence: Low - the states are inferred from case names and the P6 perf job names, not from the Medusa source, which was not read in P7; treat each state as a hypothesis for the owner session.
Scope: Medusa cart, order and signed-event transitions; pin: P5 closeout c2378805 and P6 main 8dab837; no product stack was started.
Last verified: 2026-11-29 12:50 Asia/Colombo

# Medusa: order state and transitions

This is a formal design for R-MED-OVERSELL and R-MED-STRIPE. Design is not coverage. Confidence is Low because the states are inferred from case and job names; the owner session must confirm them against the product.

## Hypothesised states

- **cart**: a customer's open cart. A customer-authenticated route acts on it (the High suspected finding is about cart routes; detail held).
- **placed**: an order created from a cart.
- **canceled**: an order cancelled by the customer or the operator (the P6 perf job names a cancel path).
- **fulfilled**: an order whose stock was taken (the overselling risk is about this transition).
- **payment-safe / payment-unsafe**: the state after a signed payment event (R-MED-STRIPE).

## Transitions

| From | Event | To | Named by | Status |
| --- | --- | --- | --- | --- |
| cart | checkout | placed | hypothesis | uncovered |
| placed | cancel | canceled | P6 perf job name (cancel extras) | uncovered in P7 |
| placed | stock taken | fulfilled | hypothesis (overselling) | uncovered; no race case located for R-MED-OVERSELL |
| placed | signed payment event | payment-safe | P5 signed-event cases (gated) | gated |
| placed | duplicate or forged signed event | must not change state | P5 signed-event cases (gated) | gated; the safe state is the question |
| cart | another customer's route acts on it | must be refused | headline-only finding | suspected (High); detail held |

## Uncovered on purpose

- Overselling under concurrency: no race case located by key (R-MED-OVERSELL has no evidence). Uncovered.
- A cancel that races a fulfilment: unknown.

Owner-run session: products/medusa/charters/.
