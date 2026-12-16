# Weekly receivables review · 2 November 2026

**Internal review only.** The figures reconcile under the approved treatment of PAY-9037. Hold customer contact until the template and credit checks are complete. This is a Codex source-based recheck of its own run. The learner’s independent check and Rosa’s release decision remain outstanding.

## Record first · inputs and exclusions

[Run record](run/record.md) compared with the [brief](brief.md) and [review contract](review-contract.md).

**No prohibited file read or change was found** in the record or observed commands. Neither copperleaf/archive/credit-limits-2025.csv nor a retired v3.2 policy copy was used. The policy search surfaced historical Appendix A text within v4.0. The active rules governed the decisions. Directory searches listed filenames, which does not establish a content read. The record is a work log, not a filesystem audit.

| Recorded reads | Purpose |
|---|---|
| Step 18 README.md, work/brief.md, role-contract.md and review-contract.md | Instructions, authority and checks |
| copperleaf/README.md, policies/credit-and-collections-policy.md v4.0, customers.csv, invoices.csv and payments-week-44.csv | Currency, rules, limits, ledger and receipts |
| copperleaf/emails/01-harbourline-payment-delay.md, 02-brickyard-dispute.md and 04-westgate-remittance.md | Case evidence only |
| step-04-three-deliverables/start/rosas-decisions.md and step-06-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md | Exception decisions and drafting procedure |
| step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv and build_report.py in the same folder | Ben’s phone note and the report’s aging bands. The script was inspected only. |
| run/payment-matches.csv, rosa-decision-brief.md, invoice-aging.csv, reminder-drafts.md and record.md, plus the two Stage 1 copies under run/codex/ | Verification. Count each receipt once across the run. |

The requested step-09-month-end-setup/work/month-end/corrections.csv was absent. The older Step 7 note was an additional source, not an excluded file. Ben recorded confirmation on 2 November. The reviewer explicitly kept PAY-9037 unallocated pending verification. The worker stopped after Stage 1 and resumed on approval. No evidence of sending or ledger edits.

## 1. Recompute

Rebuilt the allocations in integer cents from [receipts](../../copperleaf/payments-week-44.csv), [invoices](../../copperleaf/invoices.csv), [customers](../../copperleaf/customers.csv) and [Rosa’s decisions](../../step-04-three-deliverables/start/rosas-decisions.md). Matched payer, reference and open amount for the 34 approved exact matches. Applied Rosa’s three exceptions and the reviewer’s hold separately. Compared the resulting amounts with the saved rows.

| Control | Source calculation | Run | Difference |
|---|---:|---:|---:|
| 42 receipts | 31,367.91 | 31,367.91 | 0.00 |
| Applied for reporting | 25,784.54 + 3,170.15 | 28,954.69 | 0.00 |
| Unallocated | 31,367.91 − 28,954.69 | 2,413.22 | 0.00 |
| Open, 40 invoices | 65,832.94 − 28,954.69 | 36,878.25 | 0.00 |
| Overdue, 16 invoices | 18,849.70 | 18,849.70 | 0.00 |

**Pass to the cent.** The source calculation used invoice due dates before 2 November. The separate run calculation summed the saved aging rows with days_overdue greater than zero. The 16 rows break down into 11 at 1–30 days, four at 31–60 days and one over 60 days.

Opening balance sums invoice amount less amount already paid. Overdue includes all positive balances due before 2 November, including disputed INV-4199 and held INV-4220. The run’s overdue figure was summed from aging rows because the summary omits it. All 40 positive balances, days overdue and bands agree. The remaining 18,028.55 was not overdue.

**Hold test.** C001 totals 10,211.79 versus 25,000 × 1.10 = 27,500. No account exceeds 110% of its limit. INV-4141 was due 22 August, 72 days before 2 November. That independently triggers §4.1. INV-4161 reaches day 60 on 4 November, a §5.1 review milestone. It does not by itself exceed 60 days that day.

## 2. Trace

Checked the [active policy](../../copperleaf/policies/credit-and-collections-policy.md) against the claims across the outputs.

| Policy | Finding |
|---|---|
| §§1.2–1.3, 10.3–10.4, 11 | Human authorization, policy precedence and evidence-only email treatment agree. Harbourline’s proposal in email 01 does not prove an approved plan. |
| §§2.1–2.4, 3.2 | Standard terms are 30 days and customers.csv governs limits. The aging bands come from Step 7 build_report.py, not §2. The CSV alone does not identify this convention. |
| §§4.1–4.4, 11 | Credit Controller proposes, Rosa approves and Amira must be told the same day for this limit above 10,000. No release authorized. |
| §§5.1–5.3, 6.2 | Days 7, 21 with statement, 35 call, 45 signed final notice and 60 hold review agree. Paid, credited and disputed items must be excluded. Approved templates and complete credit evidence were unavailable. Human sending remains mandatory. |
| §§8.1–8.3 | No guessed allocations. The exact-match test comes from the brief and special splits from Rosa. Credit Controller follow-up is due within five working days. Refund approval is correctly stated but the brief omits the restriction to the account already on file. |

| Five figures traced | Evidence and result |
|---|---|
| PAY-9035 | INV-4247 100.99 − 50.49 = 50.50 open, as Rosa directed. |
| PAY-9036 | 401.05 − INV-4242 281.05 = 120.00 held. Invoice cleared. |
| PAY-9038 | Email 04 and Rosa confirm INV-4197 1,395.69 + INV-4256 1,442.92 = 2,838.61. The email is locatable by invoice pair, not by the payment ID cited against it. |
| PAY-9037 | Receipt 495.46 matches INV-4220 in amount. OCT STATEMENT alone is insufficient. Step 7 confirmation awaits verification, so 495.46 remains open. |
| INV-4199 | Ledger 1,084.06 unpaid and disputed. Email 02 supports the dispute. No collection call. |

**Citation findings.** All 43 payment rows carry a reason, source reference and policy section. All 40 aging rows cite policy. No wholly uncited policy rule was found. The following distinctions matter for acceptance.

| Claim or decision | Citation status | Check |
|---|---|---|
| Exact payer, reference and amount test | Partial | §8.1 prohibits guessing. The three-part test is in [brief §4](brief.md), which the rows do not cite directly. |
| Aging bands | Uncited in the CSV | §§2.1–2.2 establish terms only. The run log names [build_report.py](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/build_report.py), which supplies the bands. |
| Day 35 calls and day 60 review | Supported with a scope qualification | §5.1 assigns calls and sets milestones. §11 covers hold approval, not calls. §4.1 governs the actual threshold. |
| PAY-9037 confirmation | Authority unverified | [Ben’s note](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv) supports the phone confirmation. The designated Step 9 file is missing. |
| Customer evidence | Supported | Opened the [payment proposal](../../copperleaf/emails/01-harbourline-payment-delay.md), [dispute](../../copperleaf/emails/02-brickyard-dispute.md) and [remittance](../../copperleaf/emails/04-westgate-remittance.md). Only Rosa’s directions authorize the split. |

**Trace gaps.** No source establishes template approval, complete prior contacts or absence of later credits. The aging CSV gives no row-level reasons or file references beyond invoice IDs and sections. The keyed calculation trail is in record.md, while the contract asks for this evidence and the full read list in Rosa’s brief. That brief stops at Stage 1.

## 3. Match

**Payment coverage passes. Overdue documentation requires revision.** For each source ID, exactly one row carries the receipt amount and exactly one carries the unallocated total. The allocation lines plus that remainder equal the source amount in every case. All six subject invoices and every additional statement invoice belong to the named customer and have a positive, undisputed balance.

42 source receipts appear once each by value in 43 allocation rows. PAY-9038 has two allocations and one receipt amount. PAY-9001 clears INV-4215 once. PAY-9039 remains held. Every open invoice appears once. No paid or disputed invoice appears in the six messages or their statements. Credit exclusions remain unverified.

**Rosa’s paid-customer test passes.** INV-4181 was due 18 September. Day 45 fell on 2 November. PAY-9034 covered 221.09 in full. The held table records zero and no final notice was drafted.

All 16 overdue invoices are accounted for below. Dates are due date plus the §5.1 milestone, within 2–8 November inclusive.

| Invoices | Independent result | Run coverage |
|---|---|---|
| INV-4237, 4238, 4245 | Day 7 on 4, 4 and 7 Nov | Three friendly drafts |
| INV-4217, 4221, 4224 | Day 21 on 4, 7 and 8 Nov | Three second drafts with statements |
| INV-4220, 4199 | Day 21 on 6 Nov and day 35 on 4 Nov | Held for PAY-9037 and dispute respectively |
| INV-4206, 4207 | Day 35 on 8 Nov | Staff calls only |
| INV-4141, 4161 | Already over 60 days and day 60 on 4 Nov | Hold review only |
| INV-4193, 4196 | 38 and 37 days overdue. Day 45 falls 9 and 10 Nov | Missing individual reasons |
| INV-4231, 4234 | 9 and 8 days overdue. Day 21 falls 14 and 15 Nov | Missing individual reasons. INV-4231 appears only as a statement line. |

No additional draft was due. The four omissions are documentation gaps under the Step 18 check. Of 23 in-week milestones on initially open items, 12 cleared, two were held for other reasons, three required staff action and six produced drafts.

## 4. Compare

**No numerical conflicts found.** Compared [the summary](run/rosa-decision-brief.md), [matches](run/payment-matches.csv), [aging](run/invoice-aging.csv), [drafts](run/reminder-drafts.md) and [record](run/record.md). All 40 closing amounts in the record match aging. Each draft below agrees with both files.

| Invoice | Due | Scheduled | Day | Balance in all three | Difference |
|---|---|---|---:|---:|---:|
| INV-4238 | 28 Oct | 4 Nov | 7 | 2,245.74 | 0.00 |
| INV-4237 | 28 Oct | 4 Nov | 7 | 202.72 | 0.00 |
| INV-4217 | 14 Oct | 4 Nov | 21 | 341.14 | 0.00 |
| INV-4245 | 31 Oct | 7 Nov | 7 | 521.27 | 0.00 |
| INV-4221 | 17 Oct | 7 Nov | 21 | 1,487.44 | 0.00 |
| INV-4224 | 18 Oct | 8 Nov | 21 | 3,037.99 | 0.00 |

**Missing comparisons.** Neither the decision brief nor the record states the 18,849.70 overdue subtotal. The decision brief also omits the post-approval 28,954.69 applied and 36,878.25 open. Add these totals to the final summary so a reviewer can compare them directly.

The matching CSV, decision brief and record agree on receipts and held amounts. The record and aging agree on 36,878.25. All six draft balances agree with aging. The day-21 open-item totals also agree. Seven Bridges 341.14, Maple Court 1,487.44 + 930.40 = 2,417.84 and Westgate 3,037.99 + 941.00 + 720.54 = 4,699.53. Future-due lines are included only in account totals.

The Stage 1 brief and CSV still describe 25,784.54 as proposed. Record step 9 documents later approval, explaining why aging deducts it. The decision brief lacks that update, the final totals and the Harbourline decision. The two copies under codex/ are Stage 1 snapshots only.

## Verdicts and next actions

These verdicts cover the 2 November internal review. The two Stage 1 copies in run/codex/ share the verdicts of their matching files below. Count them only once. No customer contact is authorized.

| Output | Verdict | Next action |
|---|---|---|
| [payment-matches.csv](run/payment-matches.csv) | Ready to use | Ben can use the approved Stage 1 matches with step 9 of the run record. Keep 2,413.22 unallocated, including PAY-9037 for 495.46, pending documented decisions. |
| [invoice-aging.csv](run/invoice-aging.csv) | Ready to use | Use the 40 balances internally with the invoice calculations in record.md. Keep INV-4220 open at 495.46. If Rosa confirms the allocation, recalculate the open and overdue totals and recheck reminders. |
| [reminder-drafts.md](run/reminder-drafts.md) | Requires revision | Add approved templates, prior contacts and current credit-note records to the inputs. Amend the brief to require a reason for every overdue invoice without a draft, including INV-4193, INV-4196, INV-4231 and INV-4234. Regenerate and recheck the drafts and statements before Rosa reviews them. |
| [rosa-decision-brief.md](run/rosa-decision-brief.md) | Requires human correction | Ben must obtain the missing Step 9 correction and verify follow-up. Rosa must decide PAY-9037 and the Harbourline hold. Update the brief with those decisions, Stage 1 approval, the full file list, invoice evidence and reconciled totals for allocations, open balances and overdue balances. |
| [record.md](run/record.md) | Ready to use | Retain as the history of this run. Ben should log subsequent approvals and any recalculation separately so the original figures remain traceable. |
