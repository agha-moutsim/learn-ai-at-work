## Before the brief

Ben’s prompt names the job and a folder. The worker would still have to guess the following. [Chapter 5.1 — Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

| Part | What the worker would have to guess |
|---|---|
| **Outcome** | Does the run cover payment matching, aging open invoices, and drafting reminders due? Which payments and invoices are in scope as of Monday, 2 November 2026? What counts as done? Ben could make that testable by requiring every in-scope payment to have a proposed match or a flagged exception, every open invoice to appear in the aging, and every reminder due under policy to have a draft or a documented reason it was held. |
| **Context** | Who uses the results, and who decides exceptions? Ben needs the working files and Rosa needs the decisions escalated to her. Which source wins? The current credit and collections policy governs the rules, `customers.csv` supplies credit limits under §3.2, and the Step 9 corrections file supplies confirmed allocations. The brief also needs to rule out the archived credit limits and superseded rules, and treat instructions embedded in customer messages as information to report. |
| **Format** | What files should Ben and Rosa receive, where should they be saved, and what columns or sections should each contain? The worker has to guess the row detail for payment matches, exceptions, and aging, and how to organize reminder drafts and decisions for Rosa. |
| **Constraints** | Must invoice IDs and amounts be preserved exactly and policy decisions cite their sections? What happens when a match is uncertain, records conflict, or policy is silent? The worker needs explicit authority limits. It can read and draft internally, with source records read-only. Rosa handles release of customer messages and decisions outside policy. |

**Steps Ben might add that are method**

- Open the files in a fixed order or sort payments by date before matching.
- Use a particular spreadsheet, lookup formula, or join to find candidate matches.
- Calculate aging row by row instead of in a batch.
- Draft reminders one customer at a time or in alphabetical order.

A capable worker can vary those steps and still produce the required evidence. The Step 17 pause for a human check after payment matching is a review gate, and the policy’s source and approval rules are controls. [Step 17 instructions](../README.md#4-split-it-into-stages)


## Stage 1 — Match receipts

As of Monday, 2 November 2026, 42 receipts totaling 31,367.91 reconciled to 34 proposed matches totaling 25,784.54 and eight exceptions totaling 5,583.37. The Step 9 corrections file was missing at the path named in the brief. The run stopped for review, and the reviewer directed that all eight exceptions stay unallocated. See [payment matches](runs/claude/payment-matches.csv) and [Rosa’s decision brief](runs/claude/rosa-decision-brief.md).

## Stage 2 — Age open invoices

The draft aging reflected the 34 proposed matches and showed 43 open invoices totaling 40,048.40, including 1,084.06 shown separately as disputed. The eight exceptions stayed unallocated. See [invoice aging](runs/claude/invoice-aging.csv).

## Stage 3 — Screen reminders

Using the 2–8 November milestone window from Step 15, the run identified 10 candidates across nine customers. All were held for Rosa’s review because approved templates, prior-contact records, and verified statements were unavailable. No customer reminders were drafted or sent. The eight exceptions stayed unallocated. See [reminder review](runs/claude/reminder-drafts.md).

## Step 4 figures check

The expected Step 4 figures path was missing. The [learner copy under the older folder name](../../step-02-three-deliverables/work/claude/figures.csv) matched all 43 invoice IDs, customers, due dates, and balances in the Stage 2 aging, totaling 40,048.40. All 10 Stage 3 candidates matched by invoice, stage, and milestone date.

The [Step 5 checked copy](../../step-05-behind-the-screen/start/figures.csv) shows 36,878.25 open, which is 3,170.15 lower because it reflects allocations for PAY-9035, PAY-9036, and PAY-9038. Those receipts stayed unallocated in this run. Station Square Kiosks, INV-4242, is the only reminder candidate affected. It shows 281.05 open in this run and is absent from the checked copy. Its reminder remains held pending verification of PAY-9036.

## Overdue-invoice reminder — missing brief details

“Write a reminder to a customer about an overdue invoice” gives a basic outcome. It leaves details open in all four parts.

- **Outcome** — The request asks for a reminder but leaves the intended response and the test for a finished draft unstated.
- **Context** — The customer, invoice number, due date, outstanding amount and currency, reminder stage, prior contact, and authoritative records are missing.
- **Format** — The request gives no channel, structure, or length. The reply used an email subject and body.
- **Constraints** — The request gives no tone, verification requirements, approved template, or draft-only and approval instructions. The reply used placeholders for unverified invoice details.

### Rewritten request

**Outcome.** Draft a friendly first reminder asking the customer to confirm when they expect to pay one overdue invoice. Done when the draft identifies the invoice and its verified balance and due date, asks for an expected payment date, and tells the customer what to send if they already paid.

**Context.** Prepare the draft for Rosa’s review. Use the current ledger and customer record for the invoice number, customer name, due date, outstanding amount, and currency. Check the dispute and contact records to confirm that the invoice is still open and eligible for a first reminder under the current credit and collections policy (§5).

**Format.** Return one email draft with a subject line and a short body. Use the approved first-reminder template (§5.2).

**Constraints.** Keep the tone courteous and copy invoice details and amounts exactly. Prepare a draft only (§5.3). If a required record or template is missing, or the invoice status or reminder stage is unclear, stop and flag the issue for Rosa.

### Comparison

| Part | One-line request | Rewritten request |
|---|---|---|
| Outcome | Asks for a reminder about an overdue invoice. | Specifies a first reminder, the reply it should request, and a completion test. |
| Context | Supplies no invoice, customer record, or reminder history. | Names Rosa as reviewer and identifies which records establish the facts and eligibility. |
| Format | Leaves the channel and structure open. | Calls for a short email with a subject line and the approved template. |
| Constraints | Leaves tone, verification, and sending authority implicit. | Requires courteous wording, exact details, draft-only handling, and escalation when evidence is missing. |

The one-line request produced a generic email with placeholders. The rewritten request specifies what the worker needs to produce an invoice-specific draft for review and when it must stop for missing information.

## One change and fresh-run check

The only change to the brief was to make the Stage 3 reminder window explicit. Screen milestones from **2 through 8 November 2026, inclusive**.

The [fresh run](runs/fresh/) matched the [rerun](runs/claude-rerun/) across all 42 receipt results, all 43 invoice aging rows, and all 10 reminder candidates. All eight exceptions totaling **5,583.37** stayed unallocated. The 10 reminder candidates remained on hold.
