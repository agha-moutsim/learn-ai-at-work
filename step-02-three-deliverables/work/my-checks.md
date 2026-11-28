# Step 02 checks

Report date: Monday, 2 November 2026. These results record checks of the files saved in `work/claude/`.

| Check | Result |
| --- | --- |
| Grand total | Adding the 43 open amounts in `figures.csv` gives **40,048.40**. The reported total and `Summary!B8` agree. |
| Not yet due | INV-4247 was due 4 November. 2 November minus 4 November gives **−2 days**, in **not yet due**. |
| 1–30 days | INV-4206 was due 4 October. 2 November minus 4 October gives **29 days**, in **1–30**. |
| Oldest invoice | INV-4141 was due 22 August. 2 November minus 22 August gives **72 days**, in **61–90**. |
| Matched payments | PAY-9020 closed INV-4240 and PAY-9023 closed INV-4227. Neither invoice appears among the open balances. |
| Disputed invoice | INV-4199 has **1,084.06** open at **33 days** past due. It is on its own disputed line. The age bands exclude it and `Summary!B7` reports it separately. |
| Workbook formulas | The saved workbook contains `=SUMIF(Invoices!$G$2:$G$44,A3,Invoices!$E$2:$E$44)` in `Summary!B3` and `=SUM(B2:B7)` in `Summary!B8`. |
| Agreement across all three deliverables | The workbook, memo and slides reconcile to **40,048.40 owed**. Workbook bands `Summary!B3:B6` add to **19,442.38** undisputed past due. Adding the **1,084.06** disputed balance gives **20,526.44** past due, as shown in the memo and slides. The workbook shows the component amounts. |

## Memo policy check

- **Sections 3.2, 4.1–4.3 and 11.** The current customer list supports the credit limits used. Harbourline meets the hold trigger at 72 days overdue. Ben proposes the hold, Rosa approves it, and Amira receives same-day notice if approved. New credit deliveries stop while the hold is in force. The other accounts covered do not meet either hold trigger.
- **Sections 5.1–5.3 and 11.** The reminder stages and owners agree with the schedule. Rosa signs and sends final notices. Ben checks the ledger and reminder history before following up. The memo’s phrase “eligible for reminders” overstates what the 19,442.38 subtotal establishes. It is the undisputed past-due balance, which includes invoices that have yet to reach their first scheduled reminder.
- **Sections 5.2 and 6.2.** Brickyard’s disputed invoice stays out of reminders until resolved. The other open invoice is still within terms.
- **Sections 5.2 and 8.1–8.2.** Westgate’s remittance identifies INV-4197 and INV-4256, and PAY-9038 matches the combined amount. The memo calls for a person to verify the allocation before collection follow-up. The reporting figures still leave PAY-9038 unapplied.

Word pagination was not visually verified.