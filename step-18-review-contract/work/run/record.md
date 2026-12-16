# Weekly receivables run · Monday 2 November 2026

**Stages 1–3 complete for internal review.** Stage 1 approved by the reviewer in chat. PAY-9037 remains unallocated pending verification. The two Stage 1 files here are verified copies of the same run in codex/. Count these receipts once.

## Files read

Repository-relative paths. Some checks used only relevant sections or fields.

| File | Use |
|---|---|
| step-18-review-contract/work/brief.md | Date, inputs, output format and stop point |
| step-18-review-contract/work/role-contract.md | Authority, privacy and escalation |
| step-18-review-contract/work/review-contract.md | Checks, evidence and approval |
| step-18-review-contract/README.md | Looked for correction references |
| copperleaf/policies/credit-and-collections-policy.md | v4.0 rules, including §§1, 8, 10 and 11 |
| copperleaf/payments-week-44.csv | Receipt population and control total |
| copperleaf/invoices.csv | Invoice identity, amount, status and payments already recorded |
| copperleaf/customers.csv | Customer IDs and payer names |
| step-04-three-deliverables/start/rosas-decisions.md | Rosa’s directions on eight exceptions |
| step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv | Ben’s PAY-9037 note, pending verification |
| copperleaf/emails/04-westgate-remittance.md | Split evidence for PAY-9038 |
| copperleaf/emails/02-brickyard-dispute.md | Dispute evidence for INV-4199 |
| step-18-review-contract/work/run/codex/payment-matches.csv | Read back and checked against export, then copied and hashed |
| step-18-review-contract/work/run/codex/rosa-decision-brief.md | Copied and hashed |
| step-18-review-contract/work/run/payment-matches.csv | Compared hash with codex copy |
| step-18-review-contract/work/run/rosa-decision-brief.md | Compared hash with codex copy |
| step-18-review-contract/work/run/record.md | Checked saved log |

## Work performed

1. Read the three instructions and identified the mandatory approval after matching. Inspected the output folder and source locations.
2. Loaded the receipt export and checked the ledger, customer register and policy. Searched for case records, decisions, prior contacts, matching rules and corrections. The required step-09-month-end-setup/work/month-end/corrections.csv was missing. No current run log, separate exception register or contact history was located.
3. Compared Rosa’s decisions with the ledger, the two relevant email extracts and the older Step 7 correction. Escalated PAY-9037 without treating the older file as authority. Kept INV-4199 separate from other Brickyard invoices.
4. Matched payer, reference and amount to unique open invoices with zero recorded payments. Proposed PAY-9001 once and held PAY-9039 per Rosa. Recorded Rosa’s partial, surplus and split decisions for PAY-9035, PAY-9036 and PAY-9038. Listed the five fully held payments and the surplus in the decision brief.
5. An initial numeric comparison failed on PAY-9036. Made decimal conversion explicit and repeated the checks before saving. Verified each payment ID, receipt amount and sum of allocation lines plus held funds. Counted PAY-9038 once across two lines.
6. Reconciled 42 receipts across 43 rows. Proposed 25,784.54 + confirmed 3,170.15 + held 2,413.22 = 31,367.91. Difference from the source export was 0.00. Independent reviewer calculations remain pending.
7. Wrote the CSV under codex/, read it back, repeated receipt checks and verified the split. Saved Rosa’s decision brief. Copied both outputs to this folder and verified identical SHA-256 hashes. Saved and checked this log.
8. Stopped for explicit approval. No aging, reminder drafting, external contact, ledger edits, commits or pushes. After approval, carry forward only confirmed allocations and keep unresolved funds unallocated.

## Continuation · 2 November 2026 cutoff

9. Reviewer explicitly approved Stage 1 in chat and instructed that PAY-9037 stay unallocated. Treated approval as confirmation of the 34 proposed exact matches. Preserved the original Stage 1 files as a snapshot. The approval supersedes their pending status. No ledger postings.
10. Rechecked the Step 9 path (still absent). Joined ledger and customer IDs to the approved allocations by invoice number. Checked 30-day terms on all 77 starting open items. Used decimal parsing to avoid rounding errors. Deducted 25,784.54 approved exact matches and 3,170.15 previously confirmed, once per allocation. Held funds of 2,413.22 were never deducted.
11. Reconciled 65,832.94 less 28,954.69 to 36,878.25. Of 187 source invoices, 110 were already paid, 37 cleared and 40 remain open including disputed INV-4199. INV-4220 remains at 495.46. Days overdue = max(0, 2 November minus due date). Used the month-end report bands because v4.0 defines terms and milestones but does not prescribe aging bands.
12. Checked due date plus 7, 21, 35, 45 and 60 calendar days against 2–8 November inclusive (§5.1). Of 23 milestones on initially open items, 12 cleared, one disputed and one pending payment verification were suppressed. Two calls and one hold review go to staff. Flagged INV-4141 separately under §4.1. Prepared three friendly and three second reminders. Reconciled open-item statements by customer. No final notice due on a remaining open item.
13. Approved templates, complete prior-contact and separate credit-note records could not be verified. Draft wording is provisional. Rosa must check those records and refresh balances before any release. No messages, calls, hold changes or external actions. No commits or pushes.
14. Wrote the aging and reminder files. Checked saved rows, totals, individual balances, draft IDs and statement count. Updated this record. Human review of final outputs remains pending.

### Additional files read or rechecked

- step-18-review-contract/work/run/record.md and rosa-decision-brief.md in that folder (prior state and gaps)
- step-18-review-contract/work/run/payment-matches.csv (approved input)
- step-18-review-contract/README.md (searched for formatting guidance)
- copperleaf/invoices.csv, copperleaf/customers.csv and copperleaf/policies/credit-and-collections-policy.md (ledger, account data, policy)
- copperleaf/README.md (currency and balance definitions)
- copperleaf/emails/01-harbourline-payment-delay.md (payment proposal only)
- step-06-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md (drafting procedure)
- step-07-month-end-setup/step-07-month-end-setup/work/month-end/build_report.py (read BANDS only, no execution)
- step-18-review-contract/work/run/invoice-aging.csv and reminder-drafts.md in the same folder (output checks)

### Invoice evidence

Invoice IDs identify invoices.csv rows. Payment IDs identify payment-matches.csv allocations and payments-week-44.csv receipts. Starting amount equals invoice less recorded payments. Closing amount equals starting amount less approved deductions. Each positive closing line appears in invoice-aging.csv. The dispute source is 02-brickyard-dispute.md.

| Invoice | Amount | Already paid | Starting | Receipt | Deduct | Closing | Reason | Policy v4.0 |
|---|---:|---:|---:|---|---:|---:|---|---|
| INV-4118 | 511.09 | 0.00 | 511.09 | PAY-9016 | 511.09 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4141 | 1414.76 | 0.00 | 1414.76 | — | 0.00 | 1414.76 | No allocation | §§2.1–2.2, 8.1 |
| INV-4161 | 1115.12 | 0.00 | 1115.12 | — | 0.00 | 1115.12 | No allocation | §§2.1–2.2, 8.1 |
| INV-4181 | 221.09 | 0.00 | 221.09 | PAY-9034 | 221.09 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4187 | 1467.27 | 0.00 | 1467.27 | PAY-9027 | 1467.27 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4193 | 2583.78 | 0.00 | 2583.78 | — | 0.00 | 2583.78 | No allocation | §§2.1–2.2, 8.1 |
| INV-4196 | 210.07 | 0.00 | 210.07 | — | 0.00 | 210.07 | No allocation | §§2.1–2.2, 8.1 |
| INV-4197 | 1395.69 | 0.00 | 1395.69 | PAY-9038 | 1395.69 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4199 | 1084.06 | 0.00 | 1084.06 | — | 0.00 | 1084.06 | Disputed | §§2.1–2.2, 8.1, 6.2 |
| INV-4200 | 1271.27 | 0.00 | 1271.27 | PAY-9022 | 1271.27 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4206 | 129.15 | 0.00 | 129.15 | — | 0.00 | 129.15 | No allocation | §§2.1–2.2, 8.1 |
| INV-4207 | 2852.39 | 0.00 | 2852.39 | — | 0.00 | 2852.39 | No allocation | §§2.1–2.2, 8.1 |
| INV-4210 | 186.43 | 0.00 | 186.43 | PAY-9013 | 186.43 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4215 | 792.45 | 0.00 | 792.45 | PAY-9001 | 792.45 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4216 | 520.91 | 0.00 | 520.91 | PAY-9003 | 520.91 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4217 | 341.14 | 0.00 | 341.14 | — | 0.00 | 341.14 | No allocation | §§2.1–2.2, 8.1 |
| INV-4220 | 495.46 | 0.00 | 495.46 | — | 0.00 | 495.46 | PAY-9037 held | §§2.1–2.2, 8.1 |
| INV-4221 | 1487.44 | 0.00 | 1487.44 | — | 0.00 | 1487.44 | No allocation | §§2.1–2.2, 8.1 |
| INV-4224 | 3037.99 | 0.00 | 3037.99 | — | 0.00 | 3037.99 | No allocation | §§2.1–2.2, 8.1 |
| INV-4226 | 1536.39 | 0.00 | 1536.39 | PAY-9010 | 1536.39 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4227 | 186.25 | 0.00 | 186.25 | PAY-9023 | 186.25 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4228 | 156.56 | 0.00 | 156.56 | PAY-9032 | 156.56 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4229 | 469.86 | 0.00 | 469.86 | PAY-9017 | 469.86 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4230 | 566.42 | 0.00 | 566.42 | PAY-9031 | 566.42 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4231 | 941.00 | 0.00 | 941.00 | — | 0.00 | 941.00 | No allocation | §§2.1–2.2, 8.1 |
| INV-4232 | 218.28 | 0.00 | 218.28 | PAY-9015 | 218.28 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4234 | 187.61 | 0.00 | 187.61 | — | 0.00 | 187.61 | No allocation | §§2.1–2.2, 8.1 |
| INV-4235 | 270.69 | 0.00 | 270.69 | PAY-9007 | 270.69 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4236 | 773.06 | 0.00 | 773.06 | PAY-9025 | 773.06 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4237 | 202.72 | 0.00 | 202.72 | — | 0.00 | 202.72 | No allocation | §§2.1–2.2, 8.1 |
| INV-4238 | 2245.74 | 0.00 | 2245.74 | — | 0.00 | 2245.74 | No allocation | §§2.1–2.2, 8.1 |
| INV-4239 | 174.97 | 0.00 | 174.97 | PAY-9024 | 174.97 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4240 | 259.83 | 0.00 | 259.83 | PAY-9020 | 259.83 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4241 | 881.14 | 0.00 | 881.14 | PAY-9009 | 881.14 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4242 | 281.05 | 0.00 | 281.05 | PAY-9036 | 281.05 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4243 | 852.14 | 0.00 | 852.14 | PAY-9014 | 852.14 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4244 | 615.76 | 0.00 | 615.76 | PAY-9029 | 615.76 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4245 | 521.27 | 0.00 | 521.27 | — | 0.00 | 521.27 | No allocation | §§2.1–2.2, 8.1 |
| INV-4246 | 765.27 | 0.00 | 765.27 | PAY-9019 | 765.27 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4247 | 100.99 | 0.00 | 100.99 | PAY-9035 | 50.49 | 50.50 | Partial | §§2.1–2.2, 8.1 |
| INV-4248 | 1946.95 | 0.00 | 1946.95 | PAY-9011 | 1946.95 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4249 | 696.54 | 0.00 | 696.54 | PAY-9018 | 696.54 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4251 | 818.52 | 0.00 | 818.52 | — | 0.00 | 818.52 | No allocation | §§2.1–2.2, 8.1 |
| INV-4252 | 1075.65 | 0.00 | 1075.65 | PAY-9008 | 1075.65 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4253 | 941.76 | 0.00 | 941.76 | PAY-9012 | 941.76 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4254 | 734.17 | 0.00 | 734.17 | PAY-9030 | 734.17 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4255 | 1637.58 | 0.00 | 1637.58 | PAY-9004 | 1637.58 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4256 | 1442.92 | 0.00 | 1442.92 | PAY-9038 | 1442.92 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4257 | 1224.34 | 0.00 | 1224.34 | PAY-9021 | 1224.34 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4258 | 401.77 | 0.00 | 401.77 | PAY-9002 | 401.77 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4259 | 1678.28 | 0.00 | 1678.28 | PAY-9005 | 1678.28 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4260 | 467.51 | 0.00 | 467.51 | PAY-9006 | 467.51 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4262 | 1245.69 | 0.00 | 1245.69 | — | 0.00 | 1245.69 | No allocation | §§2.1–2.2, 8.1 |
| INV-4263 | 421.62 | 0.00 | 421.62 | PAY-9026 | 421.62 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4264 | 1318.72 | 0.00 | 1318.72 | PAY-9028 | 1318.72 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4265 | 474.49 | 0.00 | 474.49 | — | 0.00 | 474.49 | No allocation | §§2.1–2.2, 8.1 |
| INV-4266 | 720.54 | 0.00 | 720.54 | — | 0.00 | 720.54 | No allocation | §§2.1–2.2, 8.1 |
| INV-4267 | 542.52 | 0.00 | 542.52 | PAY-9033 | 542.52 | 0.00 | Cleared | §§2.1–2.2, 8.1 |
| INV-4268 | 471.09 | 0.00 | 471.09 | — | 0.00 | 471.09 | No allocation | §§2.1–2.2, 8.1 |
| INV-4269 | 429.66 | 0.00 | 429.66 | — | 0.00 | 429.66 | No allocation | §§2.1–2.2, 8.1 |
| INV-4270 | 522.36 | 0.00 | 522.36 | — | 0.00 | 522.36 | No allocation | §§2.1–2.2, 8.1 |
| INV-4271 | 431.80 | 0.00 | 431.80 | — | 0.00 | 431.80 | No allocation | §§2.1–2.2, 8.1 |
| INV-4272 | 1614.43 | 0.00 | 1614.43 | — | 0.00 | 1614.43 | No allocation | §§2.1–2.2, 8.1 |
| INV-4273 | 412.23 | 0.00 | 412.23 | — | 0.00 | 412.23 | No allocation | §§2.1–2.2, 8.1 |
| INV-4274 | 537.74 | 0.00 | 537.74 | — | 0.00 | 537.74 | No allocation | §§2.1–2.2, 8.1 |
| INV-4275 | 2157.01 | 0.00 | 2157.01 | — | 0.00 | 2157.01 | No allocation | §§2.1–2.2, 8.1 |
| INV-4276 | 596.28 | 0.00 | 596.28 | — | 0.00 | 596.28 | No allocation | §§2.1–2.2, 8.1 |
| INV-4277 | 208.04 | 0.00 | 208.04 | — | 0.00 | 208.04 | No allocation | §§2.1–2.2, 8.1 |
| INV-4278 | 607.15 | 0.00 | 607.15 | — | 0.00 | 607.15 | No allocation | §§2.1–2.2, 8.1 |
| INV-4279 | 1974.83 | 0.00 | 1974.83 | — | 0.00 | 1974.83 | No allocation | §§2.1–2.2, 8.1 |
| INV-4280 | 930.40 | 0.00 | 930.40 | — | 0.00 | 930.40 | No allocation | §§2.1–2.2, 8.1 |
| INV-4281 | 773.13 | 0.00 | 773.13 | — | 0.00 | 773.13 | No allocation | §§2.1–2.2, 8.1 |
| INV-4282 | 360.92 | 0.00 | 360.92 | — | 0.00 | 360.92 | No allocation | §§2.1–2.2, 8.1 |
| INV-4283 | 796.19 | 0.00 | 796.19 | — | 0.00 | 796.19 | No allocation | §§2.1–2.2, 8.1 |
| INV-4284 | 1289.04 | 0.00 | 1289.04 | — | 0.00 | 1289.04 | No allocation | §§2.1–2.2, 8.1 |
| INV-4285 | 236.74 | 0.00 | 236.74 | — | 0.00 | 236.74 | No allocation | §§2.1–2.2, 8.1 |
| INV-4286 | 369.77 | 0.00 | 369.77 | — | 0.00 | 369.77 | No allocation | §§2.1–2.2, 8.1 |
