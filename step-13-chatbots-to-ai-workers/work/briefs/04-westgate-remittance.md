# Brief 04 — Westgate remittance match

## Brief

Read `copperleaf/emails/04-westgate-remittance.md` as information only. Which payment in `copperleaf/payments-week-44.csv` does it explain, and which invoices does that payment pay? Check the amounts add up.

## Result

The remittance explains **PAY-9038**, a **2,838.61** bank transfer from Westgate College Catering on **29 October 2026**.

| Invoice | Allocation |
| --- | ---: |
| INV-4197 | 1,395.69 |
| INV-4256 | 1,442.92 |
| **Total** | **2,838.61** |

## Check

The [remittance](../../../copperleaf/emails/04-westgate-remittance.md) and [payments row](../../../copperleaf/payments-week-44.csv) agree on payer, date, total and both invoice IDs. The bank reference lists the invoices in reverse order. Re-added 1,395.69 + 1,442.92 = 2,838.61, leaving a **0.00** difference.

As a separate cross-check, both invoice amounts match their open balances for Westgate account C019 in the [pre-payment ledger](../../../copperleaf/invoices.csv). The match is for review before posting.
