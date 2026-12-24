# Copperleaf receivables case file

Initial snapshot as of Monday, 2 November 2026. Start here at each run. These are dated observations, decisions and exceptions. Verify against the current approved records before relying on an entry. Keep human confirmations and worker proposals distinct. Add dated draft observations below the snapshot without rewriting the history. Only authorized staff record official decisions.

## Confirmed evidence and open follow-ups

| Case | Latest known as of 2 November | Next owner and evidence |
| --- | --- | --- |
| PAY-9037 / INV-4220, Riverside | Ben confirmed by phone on 2 November that the 495.46 receipt clears INV-4220. Count the correction once. | Ben verifies the current ledger. [Confirmation](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv) |
| PAY-9039, Sunny Side | 792.45 held. Another receipt, PAY-9001, references the same invoice, INV-4215. | Ben confirms intended use. [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md) and [receipts](../../copperleaf/payments-week-44.csv) |
| PAY-9040, Quarry Lane | 152.91 held. INV-4122 already shows paid. | Ben requests remittance evidence. [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md) and [ledger](../../copperleaf/invoices.csv) |
| PAY-9041, Kestrel | 640.00 held. Payer and reference do not establish an invoice match. | Ben confirms payer and intended invoice. [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md) and [receipts](../../copperleaf/payments-week-44.csv) |
| PAY-9042, Little Fern | 212.40 held. Reference INV-9999 is absent from the supplied ledger. | Ben requests corrected remittance. [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md) and [ledger](../../copperleaf/invoices.csv) |
| PAY-9036, Station Square | Rosa directed 281.05 to INV-4242 and held the surplus of 120.00. A refund request also asked for changed details. Approval and posting status require verification. | Ben verifies posting and Rosa reviews the possible fraud exception under §9.4. [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md) |
| PAY-9035, Bluebell | Rosa directed a 50.49 part-payment to INV-4247, leaving 50.50 open if posted. | Ben verifies posting. [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md) |
| PAY-9038, Westgate | Rosa confirmed the 2,838.61 split, 1,395.69 to INV-4197 and 1,442.92 to INV-4256. | Ben verifies both postings. [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md) |
| INV-4199, Brickyard | 1,084.06 disputed. Keep the invoice outside regular aging bands and suspend its reminders until resolved. | Ben verifies the dispute status and Rosa handles escalation. [Ledger](../../copperleaf/invoices.csv) and [dispute email](../../copperleaf/emails/02-brickyard-dispute.md) |
| C001, Harbourline | The 29 October email describes delayed payment and a possible payment plan. Approval of a plan or hold release has not been evidenced. | Rosa verifies the current balance and any approved plan or hold decision. [Customer email](../../copperleaf/emails/01-harbourline-payment-delay.md) |

The four fully held receipts plus the Station Square surplus total 1,917.76 on Rosa's decision basis after Ben's Riverside confirmation. Ben checks unresolved receipts against the current unallocated account and follows up under policy §8.2.

## First Monday comparison

The [saved corrected Step 9 report](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/october-report.md) and [review notes](../../step-09-month-end-setup/NOTES.md) record 39,552.94 open and 5,087.91 unallocated. That report includes the Riverside correction and leaves PAY-9035, PAY-9036 and PAY-9038 fully unallocated. Rosa's decisions direct 3,170.15 across those three receipts, leaving the Station Square surplus held. Keep these reporting bases distinct. Rosa verifies what was actually posted before the result is used as a current ledger view.

## Draft run entries

Add the run date, job, input or report link, payment or invoice IDs, status and evidence, reviewer, deadline and open decision. Reuse existing IDs on a replay and retain the earlier evidence when a status changes.

- **2 November 2026 · Monday report (simulated).** [Report](runs/monday-report/2026-11-02/report.md) and [review](runs/monday-report/2026-11-02/checker-review.md). Draft for Rosa, Monday 09:00 review. Confirm live posting status for the Station Square, Bluebell and Westgate items before live use.

- **3 November 2026 · Unmatched-payment check (simulated) · PAY-9043.** [Run](runs/payment-check/payments-2026-11-03/payment-check.md) · [inbox receipt](inbox/payments-2026-11-03.csv). **Unallocated for Ben**, 1,414.76. Similar payer name and equal balance on INV-4141 were leads. The reference gives no verified invoice ID. Ben reviews by end of 04 November 2026 and requests remittance by 10 November 2026 on a Monday–Friday calendar. No allocation posted.
