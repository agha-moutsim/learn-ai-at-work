# Step 13 — Where the five briefs live

I worked on all five briefs in this Codex chat using the Copperleaf files on this computer. The file reads, calculations and workbook generation ran locally. Codex supplied the prompts and drafted the written answers in this chat.

| Brief | Where the work ran | Where the result is kept now |
| --- | --- | --- |
| 01 — Total credit limits | Local CSV read and sum. Codex wrote the answer in this chat. | File in my folder — [01-credit-limits.md](briefs/01-credit-limits.md) |
| 02 — Overdue accounts for Ben | Local CSV analysis, Excel workbook generation and saved-workbook checks. | Files in my folder — [02-overdue.xlsx](briefs/02-overdue.xlsx) and [02-overdue.md](briefs/02-overdue.md) |
| 03 — Invoices due this week | Local date filtering, totals and comparison with the ledger and payments. Codex wrote the list in this chat. | File in my folder — [03-due-this-week.md](briefs/03-due-this-week.md) |
| 04 — Westgate remittance | Local reads of the email, bank payment and invoice rows, plus a check that the two invoice amounts add up. Codex wrote the match in this chat. | File in my folder — [04-westgate-remittance.md](briefs/04-westgate-remittance.md) |
| 05 — Note for Rosa | Codex drafted the note in this chat from the first four briefs, then saved it in the local checkout and checked its links there. | File in my folder — [05-note-for-rosa.md](briefs/05-note-for-rosa.md) |

## If I delete this chat

I would lose access to the chat transcript, including follow-up questions, intermediate calculations shown only here, and tool output I did not save. The five brief files and Ben’s Excel workbook would still be in `work/briefs/` on this computer. Those files contain the briefs, results and saved checks, so I can read them in the checkout or provide them to a fresh chat.

## What survived in a fresh chat

On 8 December 2026, a fresh Codex chat read only the five saved Markdown briefs and the Excel workbook. It recovered each brief’s task, result, and saved check.

| Brief | What the fresh chat recovered |
| --- | --- |
| 01 — Total credit limits | 198,500 across 30 customers. The three subtotals were 73,500, 61,000, and 64,000. |
| 02 — Overdue accounts for Ben | The 2 November snapshot showed 19,442.38 overdue across nine customers and 17 qualifying invoices. It also recovered the conditional 17,765.64 across eight customers if the Westgate and Station Square invoice balances are cleared. Both Excel tabs opened. The summary held the nine customer rows and 26,126.38 in open balances for those customers. The detail tab held 43 invoice rows, with formulas and saved values readable. |
| 03 — Invoices due this week | Bluebell’s INV-4247 had 100.99 due on 4 November, and Corner Cup’s INV-4251 had 818.52 due on 6 November. The snapshot total was 919.51. Applying Bluebell’s 50.49 receipt would leave 869.02 due that week. |
| 04 — Westgate remittance | PAY-9038 was 2,838.61. The proposed split was 1,395.69 for INV-4197 and 1,442.92 for INV-4256, with zero difference. |
| 05 — Note for Rosa | The half-page draft and its citations survived. The draft preserved the snapshot figures and the payment adjustments that still needed confirmation. |

The six files were enough to reconstruct the results and the documented checks. A fresh check of bank, ledger, or remittance evidence would require the original source files. The earlier chat transcript and unsaved intermediate output were outside this check.
