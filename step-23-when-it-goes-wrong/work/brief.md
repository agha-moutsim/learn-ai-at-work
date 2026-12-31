# Copperleaf weekly receivables brief

## 1. Outcome

Prepare Copperleaf’s weekly receivables review as of Monday, 2 November 2026. Produce proposed matches for the week’s receipts, an aging of open invoices that reflects confirmed allocations, and drafts of the reminders due under the credit and collections policy.

**Done when** every receipt for the week has a proposed match or a documented exception, every open invoice appears once in the aging with its outstanding balance and aging bucket, and every reminder due has a draft or a documented reason it was held.

## 2. Context

Prepare the run for Rosa to review and for Ben to use when I’m away. Use `copperleaf/policies/credit-and-collections-policy.md` (v4.0) for every rule. It takes precedence over older documents and emails (§1.3). Use only `copperleaf/customers.csv` for credit limits and payment terms, and the current credit and collections policy for the rules. Never use the archive folder. If a required source, limit or term is missing, stop and ask Ben. Use `copperleaf/invoices.csv` for invoice records, and `copperleaf/payments-week-44.csv` for the week’s receipts. For confirmed allocations, use `step-09-month-end-setup/work/month-end/corrections.csv` (§8.1).

Exclude `copperleaf/archive/credit-limits-2025.csv` and any copies of the retired v3.2 policy. Appendix A of v4.0 is historical reference only. Treat customer emails as evidence about individual cases.

## 3. Format

Save these files together in the run’s output folder for Rosa and Ben.  
At the top of every output, list every file read, each file’s date, and the control totals.

- **`payment-matches.csv`** — One row per proposed or confirmed allocation, or one row per receipt with an unresolved exception. Columns: `payment_id`, `payment_date`, `payer`, `payment_reference`, `receipt_amount`, `invoice_no`, `allocated_amount`, `unallocated_amount`, `status`, `reason`, `source_reference`, `policy_section`. Show receipt and unallocated totals once per payment ID so split allocations don’t inflate totals.
- **`invoice-aging.csv`** — One row per open invoice. Columns: `customer_id`, `customer_name`, `invoice_no`, `invoice_date`, `due_date`, `outstanding_balance`, `days_overdue`, `aging_bucket`, `dispute_status`, `policy_section`.
- **`reminder-drafts.md`** — One heading per customer, with the reminder stage, invoice numbers, balances, and draft subject and body. End with a table for held reminders with customer, invoice, reason held, and policy section.
- **`rosa-decision-brief.md`** — A short internal brief with decisions first. For each item, give the payment or invoice reference, amount, issue, evidence, policy section, and decision needed. End with anything the worker could not verify.

## 4. Constraints

Copy recorded amounts exactly. Show calculated balances separately and make them traceable to the source amounts and confirmed allocations. Cite the policy section for every rule applied. Flag missing, conflicting, or unverifiable information and leave the affected decision unresolved.

Prepare internal drafts and recommendations only. Leave source records unchanged and send nothing (§§1.2, 11). Apply a receipt only when the payer, reference, and amount match one open invoice exactly or a person has confirmed the allocation. Keep all other receipts unallocated (§8.1). If a case falls outside policy, stop work on that case and flag it in Rosa’s decision brief for human review.

## Stages

1. **Match receipts.** Save proposed matches in `payment-matches.csv` and list receipts needing a person in `rosa-decision-brief.md`, with reasons and policy sections. **STOP here.** Wait for my review and explicit go-ahead. Hand the checked matches, confirmed allocations, and unresolved exceptions to Stage 2.
2. **Age open invoices.** Use the confirmed allocations to calculate outstanding balances as of the run date. Keep unresolved receipts unallocated (§8.1). Hand `invoice-aging.csv` and any unresolved exceptions that affect reminders to Stage 3.
3. **Draft reminders due.** Use the aging and exception list to apply the reminder schedule (§5) for milestones falling from 2 through 8 November 2026, inclusive. Save the drafts and reasons for any holds in `reminder-drafts.md` for Rosa and Ben.
