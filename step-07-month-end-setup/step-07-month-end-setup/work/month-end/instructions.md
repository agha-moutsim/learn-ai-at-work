# Copperleaf month-end receivables report

Prepare a draft only. Do not send it.

## Inputs

- `copperleaf/invoices.csv`
- `copperleaf/payments-week-44.csv`
- `copperleaf/customers.csv`
- The Copperleaf policy
- `work/month-end/corrections.csv`

At the top of each draft, state the run date, list the files actually used, and identify the policy version used.

## Payment allocation

Follow policy section 8.1. Apply a payment only if its payer, reference, and amount exactly match a single open invoice, or if `corrections.csv` confirms the payment-to-invoice allocation. Keep all other payments unallocated.

## Invoice aging

After applying eligible payments, age every remaining open invoice as of the run date. Use the policy's aging bands and report disputed open invoices separately, outside the bands.
