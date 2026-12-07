# Brief 05 — Note for Rosa

## Brief

Write a half-page note to Rosa on what the first four briefs found, citing each file.

## Result

**To Rosa, Finance Manager**  
**Receivables review for 2 November 2026**

Copperleaf has **198,500** in current credit limits across 30 customers. The Step 02 snapshot shows **19,442.38 overdue across nine customers**. Harbourline is the largest overdue account in the snapshot at **10,211.79**, with an invoice **72 days overdue**. Ben can use the workbook to review those balances before following up. [Credit-limit check](01-credit-limits.md) · [Overdue workbook](02-overdue.xlsx) · [Overdue check](02-overdue.md)

Two invoices fall due from 2 to 6 November. The snapshot shows **919.51** due. The bank export records a **50.49** part payment against Bluebell’s INV-4247. Once that payment is confirmed in the ledger, **869.02** remains due this week. [Due-this-week check](03-due-this-week.md)

Westgate’s 29 October transfer **PAY-9038** matches **1,395.69** for INV-4197 and **1,442.92** for INV-4256, totaling **2,838.61**. Please confirm that match and review Station Square’s overpayment before relying on the overdue snapshot for collections. Clearing both overdue invoice balances would bring the snapshot to **17,765.64 across eight customers**. [Westgate remittance check](04-westgate-remittance.md) · [Overdue reconciliation](02-overdue.md)

## Check

Traced each figure to its brief and source. The [customer list](../../../copperleaf/customers.csv) shows Harbourline’s 25,000 limit, and the [invoice ledger](../../../copperleaf/invoices.csv) confirms INV-4141 was due 22 August, 72 days before 2 November. Recomputed the key reconciliations from the [snapshot](../../../step-02-three-deliverables/work/claude/figures.csv) and [payment export](../../../copperleaf/payments-week-44.csv): 919.51 − 50.49 = 869.02, 1,395.69 + 1,442.92 = 2,838.61, and 19,442.38 − 1,395.69 − 281.05 = 17,765.64. The note is a draft for Rosa.
