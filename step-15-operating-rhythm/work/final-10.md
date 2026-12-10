# Final 10 percent — Weekly reminder run

Run date: Monday 2 November 2026  
Reviewed against [first-10.md](first-10.md), the [reminder list](rhythm-run/reminder-list.md), and the [run record](rhythm-run/record.md).

## Review against the contract

| Check | Finding |
| --- | --- |
| Each reminder matches §5.1 of policy version 4.0. | Recalculated each listed stage date from the due date. For 2–8 November, four candidates hit day 7, four hit day 21 and two hit day 35. The day-60 hold candidate INV-4161 was flagged for Rosa. |
| Paid and disputed invoices are excluded. | INV-4199, marked disputed in figures row 44, was excluded and the row was recorded for Ben. All listed balances were positive in the export. Payments, credits and any additional disputes remain unverified. |
| Each reminder has the invoice ID, source row, due date, balance and stage. | All five fields were present for each candidate and matched the approved CSV and the recalculated stage. |
| All eligible invoices are covered. | The draft covers all 10 candidates from the supplied snapshot under the assumed weekly window. Complete coverage remains unverified until Rosa reconciles the snapshot with the ledger and confirmed dispute records. |
| Stop and ask when records are missing or conflict. Stay within the authorized actions. | The run identified missing evidence and stopped before release. The record reports no sending, calling, ledger changes or holds. The flags for Rosa and Ben still need human review. |

## Problems and fixes at the source

| Problem | Where it came from | Fix there |
| --- | --- | --- |
| Rosa cannot confirm complete coverage or the exclusion of all paid, credited or disputed invoices. Ben has the source row for INV-4199 but lacks the dispute reason and supporting records. | **Inputs and first 10 percent.** The invoice export contains balances and an age band. The customer file is a directory. The brief omitted a reconciled ledger and confirmed dispute records. | Add the as-of ledger, payment and credit records, and confirmed dispute records to the brief’s approved inputs. Stage the records, including the dispute evidence for Ben, then rerun and document inclusions and exclusions by invoice ID. |
| The draft wording still uses placeholders. The day-21 candidates lack verified statements. | **Inputs and first 10 percent.** The brief omitted the approved templates, statement source and required format for each draft. | Name the templates and statement source in the brief. Require one populated draft email or call script per verified candidate and a verified statement for each day-21 draft. Regenerate the drafts for Rosa. |
| The weekly cutoff and treatment of milestones reached before 2 November were assumed. These choices affect coverage. | **First 10 percent.** The brief specified the as-of date but left the inclusive window and carryover rule implicit. | State the weekly window and have Rosa specify how to handle stages reached before it. If carryover is included, add prior-contact history to the approved inputs and recalculate. |

## Approval decision

Returned with the fix by Agha Moutsim on 10 December 2026. Add verified ledger and dispute records, approved templates and statements, and an explicit weekly cutoff and carryover rule before rerunning.
