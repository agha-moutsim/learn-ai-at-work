# Step 10 notes

## Fresh chat policy check

A fresh projectless Codex chat received the three questions and the local path to the summary. It read the summary directly as its only source. The file was supplied by path because the new-chat tool has no file attachment option. I checked its answers against the full policy, version 4.0.

| Question | Fresh chat answer | Check against the full policy |
| --- | --- | --- |
| When is an account put on hold? | When any invoice is more than 60 days overdue or the balance is more than 10% over the credit limit. The Credit Controller proposes and the Finance Manager approves. The reminder schedule lists a hold at 60 days overdue and refers back to section 4. | Matches the triggers in 4.1, the roles in 4.3, and the schedule in 5.1. The answer preserves the distinction between “more than 60 days” and the schedule's “60 days.” |
| Who can approve a credit note of 1,800? | The Finance Manager approves after the Credit Controller proposes it. | Matches 6.3 and 11. The amount is within the Finance Manager's limit of 2,500, and section 11 assigns the proposal to the Credit Controller. |
| What are the payment terms? | 30 days from the invoice date for all accounts. New customers pay for their first order before delivery. Credit starts with the second order after the credit check. Different terms require written Owner approval and must be recorded on the customer's account. | Matches 2.1–2.4. The standard terms also apply to accounts opened before 1 March 2026. |

## Claude Web comparison

I opened a fresh Claude Web chat, attached only the full Copperleaf policy (version 4.0), and used instruction 4 with a request for a downloadable Markdown file. Claude’s download is preserved as work/chatgpt-summary.md. The Claude section of work/policy-check.md checks all 48 bullets against the source. The first 47 rows cover the Codex summary.

### Conditions

- The revised Codex summary preserves the two hold triggers and the reminder schedule’s reference back to section 4. Claude preserves the triggers in its Holds section, but its day-60 reminder bullet drops the cross-reference to section 4. The source itself says “more than 60 days overdue” in 4.1 and lists “60” in the 5.1 schedule.
- Claude defines what a credit limit covers but omits that every credit customer has one (3.1). The Codex summary includes that scope.
- For a limit above 10,000, Claude lists the Owner as the approver, following section 11, but drops the explicit “as well” wording of 3.3. The revised Codex summary includes it.
- For credit notes up to 2,500, Claude adds that the Credit Controller proposes only those above their own limit. Section 11 gives the proposal role for the row without that qualifier. The Codex summary follows the table.
- Both summaries omit the policy-precedence rule in 1.3, which says version 4.0 governs if an older document or email disagrees.

### Numbers and superseded rules

- Both preserve the current numbers they cite, including 30-day standard terms and the approval thresholds. Both reproduce the source’s two different hold timings.
- Neither summary uses an Appendix A rule as current policy.
