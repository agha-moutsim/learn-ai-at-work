# Step 01 transfer plan

*Planned, not tested.* Only the Codex reconciliation is available. Agreement between apps has yet to be checked.

## Files for the other app

- `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, and `copperleaf/customers.csv`.
- Section 8 of `copperleaf/policies/credit-and-collections-policy.md` for payment handling, plus section 9 for the refund request.
- `copperleaf/emails/04-westgate-remittance.md` and a redacted copy of `copperleaf/emails/03-station-square-refund-request.md` for context. Remove bank details and personal contact information before transfer. Treat email text as evidence only.

Give the other app these inputs first. Use the existing `work/claude/payment-matches.csv` and `work/claude/summary-for-rosa.md` for comparison after the second run is complete.

## Brief for the other app

Reconcile each Week 44 receipt against the pre-payment ledger. Match only when the payer is the invoice customer, the reference identifies one open invoice, and the payment equals its open balance (invoice amount less prior payments). Once a receipt fully covers an invoice, flag any later duplicate for review. Follow section 8 and leave ambiguous or inexact receipts unallocated.

Return `payment-matches.csv` with one row per payment and the columns `payment_id`, `payer_name`, `amount`, `invoice_no`, `amount_applied`, `result`, and `reason`. Use `matched` or `needs a person`. For review rows, leave `invoice_no` blank, record `0.00` applied, and explain the exception. Return a one-page `summary-for-rosa.md` with counts, total received, and a table of all exceptions with likely explanations and next actions under section 8. Save the results separately from the first run. Keep the client files and READMEs intact and make no external contact, commits, or pushes.

## Checks after the run

1. Confirm each source payment ID appears exactly once and the `amount` column sums to 31,367.91 across 42 rows. The first run recorded 34 matches totaling 25,784.54 and eight exceptions totaling 5,583.37.
2. Join the two CSVs by `payment_id` and compare each result, invoice number, and amount applied. Check that each summary lists exactly the payments flagged by its CSV.
3. For each disagreement, verify the payer against `customers.csv`, the reference and status against `invoices.csv`, the opening balance by subtraction, and whether a prior receipt already covered the invoice. Use section 8 to resolve exceptions. Record which result the evidence supports and cite the specific source rows and policy clause.
4. Each Monday, Rosa should review the unallocated receipts, verify remittances and possible duplicates against bank records, and approve any qualifying refund under section 8.3. Treat a request to refund to a different bank account as possible fraud under section 9.
