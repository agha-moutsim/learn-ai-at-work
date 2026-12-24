# Simulated unmatched-payment check

As of Tuesday, 3 November 2026. Manually triggered in ChatGPT using the [inbox CSV](../../../inbox/payments-2026-11-03.csv). The CSV was absent from this clone. It was recreated from the exact Step 21 exercise row before processing.

| Control | Result |
| --- | ---: |
| Distinct receipts | 1 |
| Receipt total | 1,414.76 |
| Amount held as unallocated in this draft | 1,414.76 |

| Payment ID | Payer and reference | Outcome | Owner |
| --- | --- | --- | --- |
| PAY-9043 | Harbour Line Hotels · HARBOURLINE OCT | Unallocated for review. No invoice was credited. | Ben |

## Evidence and follow-up

- The [customer list](../../../../../copperleaf/customers.csv) names C001 as Harbourline Hotels Group. The incoming payer name is similar, but the reference is not an invoice number present in the [ledger](../../../../../copperleaf/invoices.csv).
- INV-4141 is an open C001 invoice for the same amount. That is a lead for Ben. The evidence does not confirm that this receipt was intended for that invoice, a split, or another balance.
- The prior receipts, confirmed corrections and initial case-file entries contain no record of PAY-9043. No duplicate was found in the supplied receipts.
- Under [policy §§8.1–8.2](../../../../../copperleaf/policies/credit-and-collections-policy.md), Ben reviews by the end of 04 November 2026 and uses verified contact details to request remittance evidence within five working days of receipt, by 10 November 2026 on a Monday–Friday calendar. Only Ben may post an allocation once the evidence supports it.

The learner records their review alongside this run. No allocation was posted, no ledger or official case record was changed, and no customer was contacted.
