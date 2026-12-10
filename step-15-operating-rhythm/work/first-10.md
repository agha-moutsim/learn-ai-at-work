# First 10 percent — Weekly reminder run

## Intent

I want a weekly list of invoices that need a reminder, with drafts Rosa can review, so we follow up on time and avoid chasing customers who’ve already paid or disputed an invoice.

## Scope

Run as of Monday 2 Nov 2026. Include open invoices that hit a reminder stage and exclude paid or disputed invoices. Use `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, and §5.1 of the [repo’s collections policy](../../copperleaf/policies/credit-and-collections-policy.md) (version 4.0).

## Authority

Read the approved inputs, calculate reminder stages, and save the list and drafts for Rosa’s review. Don’t send anything or change the ledger. Flag missing or conflicting records to Rosa and give Ben the dispute evidence.

## Review contract

Have Rosa check each reminder against §5.1 and confirm no paid or disputed invoices are included. Return the invoice ID, source row, due date, balance, and stage. Approve when all eligible invoices are covered. Stop if records are missing or conflict.
