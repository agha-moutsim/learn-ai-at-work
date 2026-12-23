# Monday aged-debt report

## Trigger and inputs

Run every Monday at 07:00 in Copperleaf Finance's agreed local time zone. Confirm the zone before enabling the schedule. For the first practice run, use Monday, 2 November 2026 as the as-of date. Use the scheduled business date and approved current snapshots on subsequent runs. A manual replay of the exercise is marked simulated.

1. Read [the case file](../case-file.md) first. Verify items relevant to the report against current approved evidence and note their effective dates.
2. Read the [weekly brief](../brief.md), [Authority Envelope](../authority-envelope.md), [review contract](../review-contract.md), [payment terms](../ksor/payment-terms.md), [credit limits and holds](../ksor/credit-limits-and-holds.md), [reminder schedule](../ksor/reminder-schedule.md), [dispute rules](../ksor/disputes-and-credit-notes.md) and [policy v4.0](../../../copperleaf/policies/credit-and-collections-policy.md).
3. For the exercise use [invoices](../../../copperleaf/invoices.csv), [week 44 receipts](../../../copperleaf/payments-week-44.csv), [customers](../../../copperleaf/customers.csv) and the [confirmed Riverside correction](../../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv). Rosa uses the [saved corrected report](../../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/october-report.md) and [Step 9 review notes](../../../step-09-month-end-setup/NOTES.md) as comparison evidence. For future dates Rosa provides the equivalent approved extracts and comparison totals. Use approved redacted inputs under policy §10.

## Work and authority

Produce an internal draft. For the practice run, reproduce the saved Step 9 reporting basis using exact, unique payer/reference/amount matches and Ben's confirmed Riverside correction. These are deductions in the report calculation. Ben owns all actual allocations and ledger postings. Include a handoff note for the different treatment of receipts in Rosa's later review, as documented in the case file. For a live current report, use confirmed ledger allocations and approved corrections once each. If the job needs fresh receipt-matching decisions, stop before aging and request the run reviewer's explicit go-ahead after Stage 1 under the weekly brief.

Show the as-of date, source files and policy version, open before receipts, deductions, open now and unallocated total. Show each open invoice once, with source ID, outstanding balance and days overdue. Sum the standard aging bands and show disputed balances separately, outside those bands. List unallocated receipts, five largest customer balances against current limits, hold-trigger evidence and nearest non-triggering cases, and final-notice candidates for human review. Flag the exact day-60 policy difference to Rosa. Keep the source records read-only. The job cannot approve holds, allocate payments or contact customers.

## Output and writeback

Save report.md and run-status.md under work/runs/monday-report/ in a folder named for the as-of date. Use one record per date. On retry, use an existing completed result for the same inputs and ask Rosa to review a changed-input rerun. The status file states date, inputs, checks performed and outcome. Append a dated draft run entry to the case file with report link, exceptions, reviewer and pending decisions. Preserve confirmed history and official records.

On a cloud run, save authorized changes on a new run branch and push only that branch. Keep main untouched. Leave review and merge to the learner and leave pull request creation to people.

## Review and failure checks

Rosa checks for the expected result by 09:00 that Monday before anyone relies on it. She checks the roll-forward, receipt reconciliation, aging bands and disputed balance to the cent. The learner saves the work-checker figures report and review alongside the first run. Confirm PAY-9037 is counted once, INV-4220 is cleared on the exercise basis, and INV-4199 remains separately disputed.

If required inputs are missing, stale, inconsistent or unreadable, or controls fail, stop and save a blocked run-status.md naming the failed check, affected records and action needed from Rosa. Escalate the baseline difference before the report is used as a current ledger view. If there is no status or output by 09:00, Rosa treats the run as failed, checks the run history and arranges a manual report or a reviewed retry.

## Review contract

| What to check | Evidence to use | What counts as success | When to stop |
| --- | --- | --- | --- |
| As-of date and input readiness | Run status, named extracts, case file and policy v4.0 | The report names its date, input versions and policy. Each required input covers the reporting cutoff. | Block the run if an input is missing, stale, unreadable or inconsistent, or the reporting basis is unclear. |
| Receipt and open-balance controls | Receipt export, invoice ledger, confirmed corrections, saved corrected Step 9 report and learner's work-checker figures output | Open before receipts minus report deductions equals open now. Deductions plus unallocated receipts equals the receipt total. First-run control totals and each aging band match the learner's corrected Step 9 figures to the cent. Each checker exception has a source-backed explanation. | Withhold acceptance for any unexplained variance or figure. If new matching decisions are needed, stop before aging until the run reviewer gives explicit go-ahead. |
| Aging and customer exceptions | Invoice-level aging, Ben's PAY-9037 confirmation, dispute evidence, current customer limits and exception list | Every open invoice appears once. Bands plus the separately listed disputed balance tie to total open. PAY-9037 is counted once, INV-4220 clears on the exercise basis, and INV-4199 stays outside the regular bands and reminder candidates. Hold and final-notice evidence is routed to Rosa. | Stop on duplicate or unsupported balances, missing disputes, or unclear hold timing. Escalate differences between the exercise report and current ledger postings before live use. |
| Output and review handoff | Report, run status, draft case-file entry and cloud branch diff where applicable | Rosa can find the draft, check its evidence and see its unresolved cases. Source records are unchanged and no customer action was taken. A cloud run changes only its output and case file on its own branch. | Treat a missing status or report by 09:00 Monday as a failed run. Block release for an unauthorized change, missing handoff or failed financial check. |

Rosa records acceptance or returns the run for correction. The learner saves the work-checker output and their review alongside the first run.
