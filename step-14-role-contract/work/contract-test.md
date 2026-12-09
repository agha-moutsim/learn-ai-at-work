# Draft 1 contract test

Retested 9 December 2026 after the Runtime needs update, against [The AI Agent Factory, §2.6](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/role-contract/).

| First-draft check | Result | Quote and finding |
|---|---|---|
| Every field has an entry or an open question | **Pass** | “**Identity:** Dedicated Copperleaf receivables account (target).” The current account has an explicit open question: “Which pilot account will it use, and who provisions the dedicated account?” The other template fields are populated, including the dated pilot choice below. |
| The owner is a named person | **Pass** | “**Owner:** Rosa, Finance Manager.” |
| Authority uses one verb per action | **Pass** | “**Draft:** Prepare internal reports, review lists, dispute entries, statements, reminders, call scripts, and bank summaries.” The **Never** line includes “Send customer messages” and “change bank or contact details”. Each listed action has one authority label. |
| No AI vendor or model is named outside Runtime needs | **Pass** | “**Runtime needs:** Pilot choice, 9 December 2026: Claude task agent in the Copperleaf Receivables project, Sonnet 5.5 at default effort, pending evaluation.” The named product and model appear only in this field. |

## Could someone else run it on another vendor’s app using only this page?

**No.** The page gives them the role, authority, triggers, and continuity requirements. To run it on another app, they would need the approved input files and exact locations, the payment-matching and reminder procedures, the month-end script, the records used to resume work, and the designated output destinations. They would also need to configure the account, scheduler, and permissions, then choose the new app’s model and effort and retest using cases with expected results. Those tests should verify calculations and confirm that customer sends and bank-detail changes are blocked.
