# Rosa’s decision brief · 2 November 2026

## Decisions and follow-up

Keep **2,413.22 unallocated** under v4.0 §8.1. Rosa, resolve the evidence gap first. Ben should check prior contact and arrange Credit Controller follow-up within five working days where still needed (§8.2). No messages sent.

| Receipt | Held | Evidence and next decision | Policy |
|---|---:|---|---|
| PAY-9037 | 495.46 | Riverside’s OCT STATEMENT gives no invoice. Rosa required confirmation. Ben’s 2 Nov phone note in Step 7 identifies open INV-4220 for 495.46. Please confirm that record is authoritative or supply the missing Step 9 correction before allocation. | §8.1 |
| PAY-9039 | 792.45 | Sunny Side also paid 792.45 on 27 Oct (PAY-9001). Propose the earlier receipt for INV-4215 once. Keep the 30 Oct receipt on hold per Rosa and obtain its intended use. | §§8.1–8.2 |
| PAY-9040 | 152.91 | Quarry Lane’s INV-4122 already shows 152.91 paid against 152.91. Confirm intended use before applying anything. | §§8.1–8.2 |
| PAY-9041 | 640.00 | KESTREL EVENTS LTD has no matching customer name and KESTREL 2211 identifies no invoice. Obtain payer and invoice evidence. | §§8.1–8.2 |
| PAY-9042 | 212.40 | Little Fern’s INV-9999 is absent from the ledger. Request a corrected reference. | §§8.1–8.2 |
| PAY-9036 | 120.00 | Rosa confirmed 281.05 of 401.05 for INV-4242. Clarify the surplus. Any refund requires Finance Manager approval. | §§8.1–8.3 |

## Stage 1 reconciliation

The 42 receipts in payments-week-44.csv total **31,367.91**. The 43 rows in payment-matches.csv count PAY-9038 once across two allocations. Each receipt equals its allocation lines plus its held amount (§8.1).

- **25,784.54 proposed** across 34 exact matches. These entries in allocated_amount await review and do not reduce balances.
- **3,170.15 confirmed** by Rosa across three receipts. PAY-9035 covers 50.49 of INV-4247’s 100.99, leaving 50.50. PAY-9036 covers INV-4242’s 281.05 in full. PAY-9038 covers INV-4197 (1,395.69) and INV-4256 (1,442.92) in full, matching Westgate’s 2,838.61 remittance (§§8.1, 10.3).
- **2,413.22 held** across five whole receipts and one surplus. Difference against the export is **0.00**.

Reviewer to reconcile independently and explicitly approve before Stage 2 (§10.4 and review contract). No ledger changes, aging or reminders.

## Files read

Paths relative to the repository. CSV references use the filenames below and the relevant record IDs.

- step-18-review-contract/work/brief.md, role-contract.md and review-contract.md in the same folder
- copperleaf/policies/credit-and-collections-policy.md (v4.0)
- copperleaf/payments-week-44.csv, copperleaf/invoices.csv and copperleaf/customers.csv
- step-04-three-deliverables/start/rosas-decisions.md (2 November directions for PAY-9035 through PAY-9042)
- step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv (supporting evidence only)
- copperleaf/emails/04-westgate-remittance.md and copperleaf/emails/02-brickyard-dispute.md (INV-4199 is disputed in invoices.csv and separate from the Brickyard matches)
- step-18-review-contract/README.md (source location check)
- step-18-review-contract/work/run/codex/payment-matches.csv (output verification)

## Not verified

The required step-09-month-end-setup/work/month-end/corrections.csv was absent. I could not verify whether further corrections exist, or locate a current run log, prior-contact history or separate open-exception register. Rosa should check these before approval. Customer follow-up remains unverified.
