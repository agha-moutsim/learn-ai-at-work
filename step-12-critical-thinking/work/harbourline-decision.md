# Harbourline Hotels Group | Credit decision

**To Amira, Owner and Managing Director**  
**Evidence date 2 November 2026**

**Decision and authority.** Put Harbourline (C001) on credit hold if the decision-date ledger confirms the overdue trigger. The Credit Controller proposes the hold and Rosa, Finance Manager, approves it. Amira must be notified that day because the credit limit exceeds 10,000. Only Rosa can lift the hold. [Credit and Collections Policy §§4.1–4.4 and 11](../../copperleaf/policies/credit-and-collections-policy.md)

## Checked facts

- C001 is listed as **Active - under review**, with a **25,000** credit limit. [customers.csv, row 2](../../copperleaf/customers.csv#L2)
- Five overdue invoices total **10,211.79**, within the limit. The oldest, **INV-4141**, has **1,414.76** open and was **72 days overdue** on 2 November, measured from its 22 August due date. Another open invoice was **58 days overdue**. [figures.csv, rows 28, 36, 39, 40 and 43](../../step-02-three-deliverables/work/claude/figures.csv)
- Harbourline says a finance system change delayed payments and its three fully booked hotels rely on weekly deliveries. It expects to pay by month-end and proposes a November–December split if needed. [29 October email, lines 8–12](../../copperleaf/emails/01-harbourline-payment-delay.md#L8-L12)

## Options and recommendation

| Option | Policy and implication |
| --- | --- |
| Hold now | An open invoice more than 60 days overdue requires a hold. Pause new deliveries on credit once Rosa approves (§§4.1–4.3). |
| Hold with a route to lift it **(recommended)** | Confirm the trigger, place the hold, then seek payment or a written plan with firm amounts and dates. Only Rosa can lift it once the cause clears or a written plan is agreed (§4.4). |
| Keep delivering | Continuing on credit while the hold applies would depart from §4.2. Ask whether Harbourline can prepay its next order. §4.2 restricts credit deliveries. |

The recommended option follows the policy and gives Harbourline a way to restore credit deliveries without relying on its payment forecast.

## Assumptions and what would change the recommendation

**Assumption.** The supplied ledger represents the post-payment position on 2 November. Its open balances need checking against payments and credits posted by the decision date.

If that check shows the overdue trigger has cleared and neither §4.1 trigger applies, withdraw the hold proposal or ask Rosa to lift an existing hold. An agreed written payment plan also gives Rosa grounds to lift an existing hold.

## Objections considered

- **The old invoice may already be paid.** Verify the posted balance on INV-4141 before approval.
- **Clearing one invoice may still leave the account eligible for a hold.** Recalculate overdue days for every open invoice at the decision date, including the one already at 58 days.
- **Interrupting supply could hurt the hotels and the relationship.** Discuss prepayment and an agreed written plan promptly.
- **The delay sounds temporary.** The email establishes Harbourline’s expectation and fallback proposal. Follow up for cleared payment or agreed written terms.