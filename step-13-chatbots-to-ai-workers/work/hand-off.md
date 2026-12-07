# Step 13 — Brief 3 hand-off

## Instructions sent to the fresh chat

> Run Brief 3 as a self-contained task. Use only C:/Users/Agha Moutsim/Documents/GitHub/learn-ai-at-work/step-02-three-deliverables/work/claude/figures.csv. Read that CSV directly and do not consult prior chats, the previous brief, or other data files.
> 
> List every row with a positive amount_open and due_date from Monday 2 November 2026 through Friday 6 November 2026, inclusive. Use the snapshot amounts as recorded. In a Markdown table give invoice number, customer, due date and open amount, sorted by due date and invoice number. Give the total to two decimal places. Check that the selected rows match the CSV and independently re-add the amounts. Name the source and filter in the result.
> 
> Save the result as outputs/hand-off-result.md in this fresh chat's local workspace so it can be copied to step-13-chatbots-to-ai-workers/work/hand-off-result.md. In your final response report the staging file's absolute path, row count, and total. If you cannot save the file, return the full Markdown result. Send no messages outside the chat and do not modify source files, commit or push.

## Execution and comparison

The task ran in a new, local Codex chat on 8 December 2026. It started with the instructions above and completed without follow-up input in about 39 seconds. The fresh chat saved its result in its local workspace. I copied the result into the Step 13 work folder for review. [Hand-off result](hand-off-result.md)

I compared invoice number, customer, due date, and amount for both rows with [Brief 3](briefs/03-due-this-week.md). Both matched. Bluebell Tea House’s INV-4247 showed 100.99 due on 4 November, and Corner Cup Coffee Co.’s INV-4251 showed 818.52 due on 6 November. The total matched at 919.51.

Brief 3 also checked the separate payment export and calculated a conditional total of 869.02 after applying Bluebell’s 50.49 receipt. The hand-off used the CSV snapshot as instructed. The match is on the snapshot result.
