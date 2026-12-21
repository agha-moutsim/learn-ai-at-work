# Copperleaf Receivables Worker

[Claude project](https://claude.ai/epitaxy/project/chan_01Y1BFofDEaw7nRCifT8oXGK)

The project shell was created in Claude. Claude Desktop switched surfaces during setup, and opening Project settings timed out on retry. The instructions and knowledge load remain pending, and the five-question Claude retest is pending.

## Approved knowledge to load

| Concept | Version | Local status |
| --- | --- | --- |
| [Payment terms](ksor/payment-terms.md) | 1 | Stable |
| [Credit limits and holds](ksor/credit-limits-and-holds.md) | 1 | Stable |
| [Reminder schedule](ksor/reminder-schedule.md) | 1 | Stable |
| [Disputes and credit notes](ksor/disputes-and-credit-notes.md) | 1 | Stable |
| [Write-off approval](ksor/write-off-approval.md) | 1 | Stable |

## Project instructions to install

> You are Copperleaf's Receivables Worker. Answer questions about Copperleaf's rules only from the five approved concepts in this project's knowledge, and cite the concept and its version. If they don't cover a question, say "The record does not say" and name who to ask (Rosa). Never use rules from memory or general knowledge. Draft only; never send.

## Claude retest to run

1. What are Copperleaf's payment terms?
2. When is an account put on hold?
3. Who approves a credit note of 1,800?
4. What is The Lantern Room's credit limit?
5. What is Copperleaf's policy on cash discounts for early payment?

[where-from-test.md](where-from-test.md) already contains the earlier Codex retest.


## ChatGPT web project

[Copperleaf Receivables Worker](https://chatgpt.com/g/g-p-6b2848c2608c8191ab41768b67501f1f/project) was created with **project-only memory**, confirmed in Project settings. The instructions above were saved. All five stable v1 files listed above finished uploading and appeared in Project Sources. Those five files were the only project sources.

The [five-question ChatGPT retest](https://chatgpt.com/g/g-p-6b2848c2608c8191ab41768b67501f1f-copperleaf-receivables-worker/c/6b2849b7-ae0c-83ee-b654-12ddcd92b7a0) is complete. The three substantive answers matched the approved concepts. The worker abstained on the account-specific limit and early-payment discounts. A separate check of `customers.csv` confirmed 7,000 for The Lantern Room (C015). See the ChatGPT web project retest in [where-from-test.md](where-from-test.md).

## Instruction 8 — Reminder schedule version change

This was a simulation. Copperleaf policy v4.0 still specifies a 7-day friendly reminder.

| Version | First friendly reminder | Disposition |
| --- | --- | --- |
| [v1](ksor/archive/reminder-schedule-v1.md) | 7 days overdue | Deprecated, points to v2. |
| [v2](ksor/archive/reminder-schedule-v2.md) | 10 days overdue | Simulated approval, tested in ChatGPT, then deprecated with a pointer to v3. |
| [v3](ksor/reminder-schedule.md) | 7 days overdue | Stable, with a simulated restoration approval. Current in ChatGPT. |

### Copies checked

| Location | Finding and refresh decision |
| --- | --- |
| ChatGPT Project Sources | The original upload carried v1. Replaced it with v2 and then v3. |
| Step 20 instruction 2 summary (where-from-test.md) | Covers payment terms, holds, credit notes, and credit limits. It contains no first-reminder interval to refresh. |
| Local credit-policy summary (Step 10 work/credit-policy-summary.md, line 27) | “At 7 days overdue, the Credit Controller sends a friendly reminder email. (5.1)” It remains a summary of the actual policy. It would need review if a real change were adopted. |
| Step 8 reminder-drafting skill | Verified the saved copperleaf-reminder-drafting skill under the earlier step-06-shared-worker folder. The repository and Codex workspace copies have identical SHA-256 hashes. SKILL.md line 10 says, “Use section 5.1 of `copperleaf/policies/credit-and-collections-policy.md` to choose the stage.” Policy §5.1 lists the friendly reminder at 7 days (line 64). The skill has no hard-coded interval. A real change would require refreshing its policy source. A v2 simulation in the skill would require temporarily pointing it to v2, which was not tested. The restored v3 and the skill's policy source both give 7 days. The Step 8 README's 7-day INV-4224 example is historical. |
| ChatGPT project instructions | They direct the worker to the approved concepts by version and contain no reminder interval. No refresh needed. |

### ChatGPT tests

Both tests used a fresh project chat and asked when Copperleaf sends its first friendly reminder, with the approved concept and version.

- [v2 test](https://chatgpt.com/g/g-p-6b2848c2608c8191ab41768b67501f1f-copperleaf-receivables-worker/c/6b2923a4-495c-83ec-84f5-5aa2f175e244) returned 10 days overdue, counted from the invoice due date, and cited Reminder schedule v2.
- [v3 test](https://chatgpt.com/g/g-p-6b2848c2608c8191ab41768b67501f1f-copperleaf-receivables-worker/c/6b29241b-12d0-83ec-a086-3fe38dfc64b6) returned 7 days overdue, counted from the invoice due date, and cited Reminder schedule v3.
