# Step 15 notes

## Step 15 — Same prompt, two chats

Both runs used the same prompt: `Do this week's reminders.`

| | Ordinary ChatGPT chat | Fresh Claude chat in the bootcamp project |
| --- | --- | --- |
| Context | Attached figures and customer CSVs. | No attachments. The reply named the project’s figures file, customer list, and collections policy v4.0. |
| Date and rules | Treated “this week” as 7–13 December 2026. Found 43 invoices across 19 customers, flagged disputed invoice INV-4199, and asked for a current export or confirmation that the 2 November snapshot was still valid. | Chose 2 November 2026 as the Copperleaf run date. Named the §5.1 thresholds, proposed excluding paid invoices and INV-4199, and reserved final notices and hold decisions for human review. |
| Result | Stopped for data confirmation. No reminder list was produced. | Returned a plan and waited for go-ahead. The plan called for drafts only, with uncertain items flagged for a person. No reminder list was produced. |

The project context gave Claude enough to name the relevant policy, choose a simulation date, and propose rules and limits before starting. The date was still an inference. Claude also proposed using the highest stage already reached, which differs from the 2–8 November milestone window used in the Step 15 run. The reply did not settle the weekly cutoff or carryover rule. The app, model, and supplied context differed between the two chats, so this comparison does not isolate the effect of the project setup.

[Ordinary ChatGPT chat](https://chatgpt.com/c/6b1aed07-8ef4-83ee-9615-315a9e5ecacf) · [Saved ordinary reply](work/one-line-run.md) · [Claude project chat](https://claude.ai/chat/97fd0f4b-f7c4-4bb8-bc4b-90a8ccd3adc8)
