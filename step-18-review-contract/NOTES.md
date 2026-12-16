# Step 18 notes

## What the four checks caught

These findings come from [Codex’s review](work/review.md) of the 2 November run.

1. **Recompute.** The source files gave 31,367.91 in payments, 36,878.25 still open and 18,849.70 overdue. All three matched the run to the cent. The overdue total includes the disputed invoice and the 495.46 still open on INV-4220, so the full overdue amount cannot be used as a reminder list.
2. **Trace.** The brief pointed to a missing Step 9 corrections file. Ben’s phone confirmation appeared in Step 7. I approved keeping PAY-9037 unallocated and holding the reminder until Rosa verifies it. The review also found that the aging bands came from the month-end script and that the approved reminder templates were missing.
3. **Match.** All 42 receipts counted once across 43 rows because PAY-9038 covered two invoices. PAY-9034 cleared INV-4181, so the worker correctly excluded it from final notices. No draft included a paid or disputed invoice. Four overdue invoices (INV-4193, INV-4196, INV-4231 and INV-4234) had no milestone that week. The run should have explained each omission.
4. **Compare.** All 40 balances in the run record matched the aging file, and all six drafts used the correct amounts. Rosa’s brief still showed the Stage 1 proposals and omitted the final amounts applied, open and overdue. The brief needs those totals and the approval decision before Rosa can use it as a final summary.

Time spent: about 3.5 hours.

## Prompt I changed

I changed the run prompt to stop after Stage 1 and wait for my approval so I could verify payment matches before they affected invoice balances and reminders.

## Step 18 practice questions

**Score: 14/15 (93.33%)**

I missed Question 13. I chose C because I thought two AI workers might make the same mistakes. The correct answer was D. A second AI worker can search widely for errors, and the person signing off must verify each issue and take responsibility for the final decision.

## Check Yourself

- Flashcards: all correct (100%).
- Final quiz: 8/10 (80%).

The assessment showed only my overall score, so I could not identify any exam domains below 70%.

## My reflection

- What I learned: I learned to set clear review criteria before delegating a task and independently verify the results against the source files. Even when totals match, individual errors can still affect customers.
- What was hard and how I got past it: The hardest part was handling PAY-9037 when the required corrections file was missing. I kept PAY-9037 unallocated, held the related reminder and flagged it for Rosa’s verification rather than risk applying the payment incorrectly.
- What I will learn next on my own: I will practice verifying payment matches, reconciling totals and flagging exceptions before reminders are sent.
