# Brief 03 — Invoices due 2–6 November 2026

## Brief

From `figures.csv`, list every open invoice due Monday 2 through Friday 6 November 2026, with customer, amount, due date and total.

## Result

| Invoice | Customer | Due date | Open in figures.csv |
| --- | --- | --- | ---: |
| INV-4247 | Bluebell Tea House | 4 Nov 2026 | 100.99 |
| INV-4251 | Corner Cup Coffee Co. | 6 Nov 2026 | 818.52 |
| | **Total** | | **919.51** |

## Check

Filtered the [supplied snapshot](../../../step-02-three-deliverables/work/claude/figures.csv) with both dates inclusive and re-added 100.99 + 818.52 = 919.51. Both amounts and due dates agree with the corresponding rows of the [pre-payment invoice ledger](../../../copperleaf/invoices.csv).

The [week 44 payments file](../../../copperleaf/payments-week-44.csv) shows Bluebell’s PAY-9035 for **50.49**, dated 27 October and explicitly referencing INV-4247. Applying that receipt would leave **50.50** on Bluebell’s invoice and bring the week’s total to **869.02**, which matches the Step 13 check figure. The result table shows the source snapshot. The payment-adjusted amount is a reconciliation for review.
