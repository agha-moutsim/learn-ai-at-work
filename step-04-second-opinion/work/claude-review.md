# Second review of bank-summary.md (Claude, independent reviewer)

Sources: goal.md, bank-summary.md, and a rebuild of the open ledger from copperleaf/invoices.csv and copperleaf/payments-week-44.csv (figures.csv was not available; only exact payment matches applied, policy 8.1). The rebuild reproduces the summary's total of 40,048.40.

## Confirmed correct

- Total outstanding 40,048.40, total past due 20,526.44, undisputed past due 19,442.38, disputed 1,084.06, and every age band (not yet due 19,521.96; 1-30 12,722.96; 31-60 5,304.66; 61-90 1,414.76; over 90 0.00).
- Harbourline Hotels Group: balance 10,211.79, 25.5% of total outstanding, oldest invoice (INV-4141) 72 days past due.
- Disputed invoice INV-4199: 33 days past due.
- 30-day terms, the 7/21/35/45-day schedule, the dispute pause (6.2) and who lifts a hold (4.4).

## Points

### 1. Cash received but not applied is left out (high confidence)

Quote: "Customers owe **40,048.40** in total."

Eight payments in payments-week-44.csv were not applied, totalling 5,583.37. The largest is Westgate's 2,838.61, which its remittance email says pays INV-4197 and INV-4256, so both invoices sit in the bands as if unpaid. The email is information only and cannot be applied (policy 8.1, 10.3), so the summary should disclose unallocated receipts rather than apply them. If Westgate's payment were applied, totals would fall to 37,209.79 outstanding and 19,130.75 past due.

Disposition: accepted. Add one line saying receipts of 5,583.37 are received but not yet allocated, so "owe" is before allocation.

### 2. Unclear whether Harbourline is actually on hold (high confidence)

Quote: "Harbourline's oldest open invoice is **72 days past due**, which meets the overdue trigger. Copperleaf stops new deliveries on credit while the hold is in place."

Nothing in the sources says a hold was proposed or approved (4.3); customers.csv shows "Active - under review". The same-day notice to the Owner (limit above 10,000) is also missing.

Disposition: accepted. State the hold's status only after Rosa confirms it; until then say the account meets the trigger and a hold is proposed or pending.

### 3. Hold rule worded as an approval rule (medium-high confidence)

Quote: "a hold requires Finance Manager approval when any invoice is more than 60 days overdue or…"

Section 4.1 makes those conditions the trigger; approval comes from 4.3 (Credit Controller proposes, Finance Manager approves).

Disposition: accepted. Reword so the conditions trigger a hold and the Finance Manager approves it.

### 4. rounds.md quotes text that is not in the current summary (high confidence)

Quote (from rounds.md): "Largest customer balance. Harbourline Hotels Group owes **10,211.79**" appears "after the table".

The current summary has no such paragraph. Round 1's three changes are already in the draft, there is no Round 2, and rounds.md says goal.md "was absent from the checkout".

Disposition: accepted. Regrade the current text as Round 2 against goal.md and keep the Round 1 quotes as history.

### 5. goal.md has the expected figures written into its grading guide (medium confidence)

The expected figures came from the same computation as the draft, so the draft passes by construction. The independent rebuild above now supports them.

Disposition: checked, not a problem for the summary's figures; note for next time that the guide should be written before the numbers are known.

### 6. Smaller points (low to medium confidence)

- The largest exposure has no credit-limit context (10,211.79 against a 25,000 limit, about 41%).
- The table mixes bands and subtotals.
- "Amounts are in Copperleaf's local currency" reads oddly to a bank.
- Only the top three balances were checked against their limits; none exceeds 110%.

Disposition: accepted for the limit context and the currency line; rejected for the table (the bold subtotals reconcile and the layout is readable); the limit check is checked, not a problem for the top three.
