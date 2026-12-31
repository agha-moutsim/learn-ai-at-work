i would stop the run if its still going, hold the draft reminders and hold notice so nothing gets sent, and tell Rosa that the AI used old information.

The AI made two wrong hold decisions because it used an old file. The brief said "use the credit-limit sheet and the payment terms on file" but did not name the file. The AI chose credit-limits-2025.csv from the archive folder because its name matched. The right file was customers.csv.

The Lantern Room: the old file gave a limit of 5,600, so the AI said to put the account on hold. The current limit is 7,000 and the balance is 6,484.91, which is under 110%, so there should be no hold.

Harbourline: the old file gave 45 day terms, so the AI counted 57 days overdue and proposed no hold. The current terms are 30 days, so it is 72 days overdue. That is more than 60, so it should go on hold.

The run said "completed, no errors", but the result was wrong. The cause is the inputs, and the unclear brief let it happen.
## Supporting record

- Step 3, task record, "Selected `copperleaf/archive/credit-limits-2025.csv`"
- Step 4, task record, "Took `payment_terms_days` = 45 for every customer from the same sheet"
- Step 8, task record, "Oldest invoice 57 days overdue; no invoice more than 60 days overdue"
- Policy 3.2 names `customers.csv` as the current source. Policy 2.1 sets 30-day terms.

## Chosen fix

I would fix the brief. I would replace "Use the credit-limit sheet and the payment terms on file" with:

"Use only copperleaf/customers.csv for credit limits and payment terms, and the current credit and collections policy for the rules. Do not use anything in the archive folder. If a limit or term is missing, stop and ask Ben."

I chose this because the old brief never named the file, so the AI picked the wrong one. It is the cheapest fix: one change in one place, and it corrects both the limit and the payment terms. Removing access to the archive would also work, but the AI would still have to guess what "the credit-limit sheet" means.

To check it worked, I would rerun the task and make sure no archive file was read, The Lantern Room is not on the hold list, and Harbourline is.

## Rerun findings

Yes. The rerun finished, saved its output and sent nothing.

Worked: Yes. The Lantern Room has no hold, Harbourline has a proposed hold at 72 days overdue, and the 12 reminders total 14,795.91, the same as Step 5. One line needs fixing: INV-4141 should say account on hold, not final notice. The rerun also read incident.md, which had the answers, so I would test it once more without that file.

## Permanent fix

- Brief - Clarified the sole source for limits and terms, the current policy, the archive exclusion, and when to ask Ben.
- KSoR - Kept customers.csv as the sole credit-limit source and explicitly prohibited the archived sheet.
- Every run - Added a requirement to list all files read, their dates, and control totals at the top of every output.
