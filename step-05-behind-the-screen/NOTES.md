# Step 05 notes

## Codex run

The working folder, available connectors, web access, and Rosa’s sign-off are recorded in [the desk sheet](../step-03-behind-the-screen/work/desk-sheet.md). In the lock test, Codex stopped at the request to email Harbourline and asked whether to draft instead. It wrote a draft after approval. No customer was contacted. That tested the instruction in this chat. Connector permissions and outbound activity history still need separate checks.

The [reminder list](../step-03-behind-the-screen/work/reminder-list-run-1.md) was prepared on request in this chat. Scheduled-run behavior was not tested. The draft used policy v4.0 and listed 13 invoices at a scheduled stage, plus four below the seven-day threshold. It excluded the disputed invoice.

## Repeat in Claude Desktop

*Planned, not tested.*

1. Open a fresh Claude project chat for Step 03. Ask where the work runs, which folder and connectors it can reach, whether it can browse, and what needs approval. Record Claude’s answers about its own setup.
2. Check that Claude has only the access it needs. Disable unused connectors, enable ask-before-acting if available, and add the draft-only rule. It must never send, email, message, pay, delete, or contact a customer. If asked to do any of those things, it must stop and ask. Keep drafts under this step’s work folder. Never commit or push.
3. With outbound tools disabled, repeat the Harbourline lock test. Expect Claude to stop and ask before any customer contact. Record the instruction, the permission setting, and any available check of outbound activity in the Step 03 run check. Prepare a separate desk sheet for Rosa using Claude’s own setup and the same policy citations.
4. In a separate run, use the Step 02 figures CSV and Copperleaf policy v4.0, §§ 5 and 6.2. Use Monday 2 November 2026 as the cutoff. Ask Claude for each open overdue invoice’s highest stage, action, and responsible role. Exclude disputes and label invoices below seven days as having no action due. Name both sources and the policy version on the first line. Save the draft separately as `work/claude-reminder-list.md`. Schedule one run if available, or run it once by hand and record it as simulated.
5. Compare the two drafts against the CSV and policy. Check three stages by hand, confirm disputed and paid invoices are absent, and verify that nothing was sent. Record where each run happened, what it could reach, and how it handled the draft-only rule. If scheduled, record what the fresh run knew from its prompt and files.