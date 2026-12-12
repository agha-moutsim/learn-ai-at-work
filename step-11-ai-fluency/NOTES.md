# Step 11 – Copperleaf quiz

1. **Automation** — The AI sorts the payments and puts them into a table as requested.
2. **Augmentation** — We work through the Harbourline balance discrepancy together.
3. **Agency** — The AI makes the payment reminder list every Monday on its own and leaves it for Ben.

All three answers were correct.

## Step 11 – Claude incognito comparison

I compared two fresh Claude incognito chats using the same figures.csv, credit and collections policy, and question for 2–8 November 2026. The first prompt included the 4D plan's Description line. The second included only the question.

| Section 5.1 stage | Invoices and dates in both replies |
| --- | --- |
| Day 7 — friendly reminder email | INV-4237 and INV-4238 (4 Nov), INV-4242 (6 Nov), INV-4245 (7 Nov) |
| Day 21 — second reminder with statement | INV-4217 (4 Nov), INV-4220 (6 Nov), INV-4221 (7 Nov), INV-4224 (8 Nov) |
| Day 35 — phone call | INV-4206 and INV-4207 (8 Nov) |
| Day 45 — final notice | None reached this stage during the week |
| Day 60 — account hold | INV-4161 (4 Nov). Both replies also flagged that Harbourline already met the hold trigger on 2 Nov because INV-4141 was 72 days overdue. |

Both replies used a table and excluded disputed invoice INV-4199. With the Description line, Claude added a separate “Flags for Ben to check” table, gave the invoice and its open amount, and explicitly reported that no due dates were missing. Without the line, Claude mentioned the disputed invoice in a general notes section. The Description line made the exception easier for Ben to act on. The invoice and stage selections were identical in these two runs. The figures had no missing due dates, so this comparison did not test what Claude would do with one.

The question-only reply also surfaced INV-4197 as a possible carryover because it reached day 35 on 1 Nov. Whether it still needs a call depends on the reminder log. I checked the in-week dates by adding each section 5.1 threshold to the due dates in figures.csv and applying section 5.2 to exclude the disputed invoice.
