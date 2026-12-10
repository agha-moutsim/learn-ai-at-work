# Weekly reminder run record — 2 November 2026

**Draft for internal review.** No customer contact, ledger changes, account holds, or approvals.

## Files read

- `step-15-operating-rhythm/work/first-10.md` — run date, approved inputs, scope, authority and review checks.
- `step-15-operating-rhythm/work/role-contract.md` — draft authority, human review and escalation limits.
- `step-02-three-deliverables/work/claude/figures.csv` — 43 invoice rows, due dates, balances and age bands.
- `copperleaf/customers.csv` — customer IDs matched by customer name.
- `copperleaf/policies/credit-and-collections-policy.md` — version 4.0, effective 1 March 2026. Used §5.1 for stages, §5.2–5.3 for checks and sending limits, and §6.2 for disputed invoices.
- `step-15-operating-rhythm/README.md` — checked the exercise’s run date and deliverable paths.

## Steps and evidence

1. Interpreted the Monday-dated weekly run as the upcoming Monday–Sunday window, 2–8 November inclusive, using the 2 November snapshot.
2. Recomputed days overdue for all 43 rows from their due dates and the snapshot date. All matched the CSV. Found no duplicate invoice IDs, no nonpositive balances and exactly one customer match per row.
3. Added 7, 21, 35, 45 and 60 calendar days to each due date. Kept stages falling within the run window. No rows fell at day 45 during the week. Stages that had already passed before 2 November were outside the window.
4. Excluded the one row marked disputed and recorded the evidence for Ben. Separated the one day-60 item for Rosa’s decision.
5. Recorded 10 provisional candidates across the three reminder stages (4 friendly emails, 4 second reminders, 2 calls), with physical CSV row numbers, invoice IDs, due dates, balances and stages. Saved internal review wording by stage in the reminder list.

## Uncertainty and stop points

- **Rosa:** The snapshot shows positive balances and identifies one disputed row. It does not independently establish which invoices had been paid, credited or newly disputed. The approved inputs also did not include an independent ledger snapshot, complete dispute records, approved templates or ledger-backed account statements. Stopped before marking any candidate eligible for release or preparing send-ready messages. Rosa needs those records before confirming all eligible invoices are covered and approving the run.
- **Ben:** Stopped follow-up on INV-4199. The figures row is the available dispute evidence. Ben needs the dispute record for its reason and supporting documents.
- **Rosa:** Stopped automatic action on the day-60 item. The account-hold decision belongs to Rosa.
