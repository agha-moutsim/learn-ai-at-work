# Brief 02 — Overdue accounts for Ben

## Brief

From `step-02-three-deliverables/work/claude/figures.csv`, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue. Save it as `02-overdue.xlsx`.

## Result

[Open Ben’s workbook](02-overdue.xlsx). As of 2 November 2026, the supplied snapshot shows **19,442.38 overdue across nine customers**. Balance includes all open amounts for each listed customer. The overdue columns use positive days overdue and exclude disputed invoices.

## Check

Re-added the 17 qualifying invoice rows independently and checked the grouped amounts and oldest days against the workbook. For example, Harbourline’s INV-4141 contributes 1,414.76 and sets its oldest age at 72 days. Its other four overdue rows bring its balance and overdue amount to 10,211.79. The workbook uses the [supplied snapshot](../../../step-02-three-deliverables/work/claude/figures.csv).

The Step 13 check figure is **17,765.64 across eight customers**. The 1,676.74 gap is exactly Westgate’s INV-4197 (1,395.69) and Station Square’s INV-4242 (281.05). Westgate’s remittance supports allocating the first amount (see [Brief 04](04-westgate-remittance.md)). Station Square’s PAY-9036 is 401.05 against an invoice for 281.05, leaving 120.00 excess. Policy §8.1 routes overpayments to unallocated payments, so clearing that invoice requires a reviewed allocation. Removing both invoice balances would produce the check figure. The workbook preserves the specified snapshot. [Week 44 payments](../../../copperleaf/payments-week-44.csv) · [Policy §§8.1–8.3](../../../copperleaf/policies/credit-and-collections-policy.md#8-overpayments-and-payments-we-cannot-match)
