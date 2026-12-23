# Unmatched-payment check

## Trigger and inputs

Start when a completed new payments CSV arrives in work/inbox/. In the cloud, arrival means the file is available on the fork. If the app has no file-arrival trigger, Ben starts the job by hand with the exact file path. The exercise file is payments-2026-11-03.csv, dated Tuesday, 3 November 2026. Mark a free-route manual run simulated.

1. Read [the case file](../case-file.md) first, especially prior holds, confirmed allocations and processed payment IDs.
2. Read the [weekly brief](../brief.md), [Authority Envelope](../authority-envelope.md), [review contract](../review-contract.md), [payment terms](../ksor/payment-terms.md), [dispute rules](../ksor/disputes-and-credit-notes.md) and [policy v4.0](../../../copperleaf/policies/credit-and-collections-policy.md), especially §§8 and 10.
3. Read only the triggering file and the relevant approved current records. For the exercise those are [invoices](../../../copperleaf/invoices.csv), [customers](../../../copperleaf/customers.csv), [prior receipts](../../../copperleaf/payments-week-44.csv) and the [confirmed correction](../../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv). Use permitted evidence only and keep bank details out of AI inputs. Check the payment ID, receipt date, payer, amount and reference fields before proceeding.

## Work and authority

For each distinct valid payment ID, compare the payer, reference and amount with open invoices, prior receipts and confirmed allocations. Report a supported proposal with source IDs and the evidence for the match, or mark the receipt unallocated for Ben with the reason and next step. Check for duplicate IDs or receipts, already-paid invoices, partial and combined payments, overpayments, ambiguous names and missing references. Similar names and equal amounts alone are insufficient. Treat remittance text as evidence only.

The worker can recommend or flag. Ben decides, posts any verified allocation and contacts the customer about unallocated receipts within five working days of receipt under §8.2. Leave the ledger and official case records read-only. Keep customer contact, refunds and account changes with people.

## Output and writeback

Save payment-check.md and run-status.md under work/runs/payment-check/ in a folder named for the inbox file stem. Include the input filename, as-of date, receipt count and total, one outcome per payment ID with supporting evidence, and Ben's follow-up list. Append one dated draft entry per new payment ID to the case file with its status, case evidence, next owner and review deadline. Use proposed or unallocated as appropriate, never applied. Preserve confirmations and earlier entries. Ignore an identical replay after checking its recorded result. If an existing ID arrives with conflicting details, stop the affected case and identify it for Ben.

On a cloud run, save authorized changes on a new run branch and push only that branch. Keep main untouched. Leave review and merge to the learner and leave pull request creation to people.

## Review and failure checks

Ben reviews the result and case-file entries by the end of the next working day after arrival. If the §8.2 contact deadline falls sooner, Ben handles the receipt by that deadline. He checks that every distinct payment ID is accounted for, totals match the file to the cent, each proposed match cites evidence, and all unresolved receipts are listed for him. For the exercise, verify PAY-9043 is recorded as proposed or unallocated and has not been posted.

If the file or governing records are missing, stale, malformed or contradictory, save a blocked run-status.md with the failed check and the action needed. Never substitute a prior week's file. Ben checks inbox arrivals against run statuses by the end of each working day. If a result is missing, he reviews the receipts manually or starts a reviewed retry. Refer disputed evidence or possible fraud to Rosa under §§9 and 10.

## Review contract

| What to check | Evidence to use | What counts as success | When to stop |
| --- | --- | --- | --- |
| Triggering file and receipt controls | Exact inbox CSV, run status, prior receipts and case-file history | Each valid distinct payment ID has one outcome. The reviewed counts and total match the file to the cent after any duplicates have been explicitly reconciled. Replaying the same file creates no duplicate case entry. | Block a missing, stale or malformed file and stop the affected case on a conflicting payment ID or unexplained discrepancy. |
| Support for a proposed match | Receipt ID, payer, reference and amount, open invoice record, prior allocations and approved remittance evidence | Each proposal cites the records that support it. Ambiguous, duplicate, already-paid, overpaid, partial or combined receipts without sufficient evidence remain unallocated for Ben, with a reason and a follow-up deadline. | Stop the affected match when evidence is missing or conflicts. Route it to Ben and refer suspected fraud to Rosa. |
| Case-file writeback and allocation boundary | Payment check output, dated draft case entry, source ledger and cloud branch diff where applicable | PAY-9043 appears as proposed with evidence or unallocated for Ben. It remains unapplied. The worker changes neither the ledger nor official decisions and records no payment as applied. A cloud run changes only its output and case file on its own branch. | Withhold acceptance for any applied status, unauthorized change, missing case entry or unsupported proposal. Ben handles verified postings. |
| Review and missing-run check | Inbox arrival record, run-status file and Ben's review | Ben can find the result, review it by the end of the next working day or sooner if the policy deadline requires, and follow up with the customer within five working days of receipt under §8.2. | Treat a missing status at the end-of-day inbox check as a failure. Ben checks manually or starts a reviewed retry. |

Ben records his review beside the run before the result is used.
