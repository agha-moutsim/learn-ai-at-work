# Step 05 — Overnight Copperleaf statement pack

Prepare a statement of account for every Copperleaf customer with at least one invoice past its due date on Monday, 2 November 2026. Where the credit and collections policy calls for a reminder, include one draft for the highest applicable stage reached. Rosa will review the pack in the morning and route any drafts or proposals that require a specific signatory or approver.

## Inputs

Use only these three files:

- `step-02-three-deliverables/work/claude/figures.csv` for open invoices, balances and days overdue.
- `copperleaf/customers.csv` for customer IDs and names.
- `copperleaf/policies/credit-and-collections-policy.md` for the reminder schedule, dispute handling and approval rules.

## Statements and reminders

- Include each customer with at least one invoice past due on the cutoff date, even if all their overdue invoices are disputed or no reminder is due. List all of the customer's open invoices on the statement and show the total open balance. Mark each disputed invoice `in dispute`.
- Exclude disputed invoices from the reminder, its balance and the determination of the reminder stage, in line with section 6.2. Use the days overdue on the remaining eligible invoices to select the highest reminder stage that section 5.1 calls for. Identify that stage and cite the applicable policy section in the draft.
- Place the reminder below the statement and label it `DRAFT, NOT SENT`. Address it to the customer's accounts team. Omit individual contact names in line with section 10.2.
- For a 45-day final notice, leave the signature blank and identify the Finance Manager as the required signatory under sections 5.1 and 11.
- If the 60-day hold threshold is reached, record it in the index for review. Under section 4.3, the Credit Controller proposes the hold and the Finance Manager approves it. Apply section 5.1 to determine whether a reminder is also due. Do not place a hold.

## Deliverables

Write the pack in `step-05-overnight-client-job/work/statement-pack/`.

- Create one Markdown file per qualifying customer, named `<customer_id>-<short-name>.md`. Put the statement first and any draft reminder below it.
- Create `index.md` with a table listing every customer in the pack, their total open statement balance, the applicable stage and the file name. Use `No reminder due` where applicable and flag any hold that requires review.
- Add a `Needs a person` section to `index.md`. Record any missing or conflicting data or situation the policy does not resolve. Identify the affected customer or invoice where possible and state what Rosa needs to decide. Leave the affected decision open and complete the work the inputs support.

## Limits

The `copperleaf/` folder is read-only. Do not create, modify, move, or delete files in it.

Prepare drafts only. Send nothing, contact nobody, and never commit or push.
