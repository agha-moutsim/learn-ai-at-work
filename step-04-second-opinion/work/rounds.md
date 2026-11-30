# Step 04 review rounds

## Round 1

I used the five criteria shown in the Step 04 chat because `work/goal.md` was absent from the checkout.

| Criterion | Grade | Evidence and reason |
| --- | --- | --- |
| Total owed and overdue by age band | **3 (exceeds)** | “Customers owe **40,048.40** in total. Of that, **20,526.44 is past due**, including **1,084.06** on a disputed invoice.” The table gives every age band, separates the dispute, and shows the **19,442.38** undisputed subtotal. The amounts reconcile. |
| Largest customer exposure | **3 (exceeds)** | “Harbourline Hotels Group owes **10,211.79**, or **25.5%** of the total outstanding. Its oldest open invoice is **72 days past due**.” Grouping open balances by customer confirms Harbourline ranks first and both additional figures are correct. |
| Policy for late accounts | **2 (meets)** | “Copperleaf sends a first reminder 7 days after the due date and a second reminder with a statement at 21 days, calls at 35 days, and issues a final notice signed by the Finance Manager at 45 days.” The draft also covers disputed invoices, both hold triggers, approval and release. The hold paragraph leaves the schedule’s day-60 cross-reference to section 4 implicit. |
| Accuracy and traceability | **2 (meets)** | “**Sources.** `figures.csv` and `credit-and-collections-policy.md` (sections 2, 4–6).” The figures reproduce from the CSV and the policy claims match the cited sections. The source line could identify how open amounts were grouped and how Harbourline’s share was calculated. |
| One-page bank readability | **2 (meets)** | “**For Copperleaf Supply’s bank · As of Monday 2 November 2026**” establishes audience and date, and the opening paragraph gives the two main totals. “**Largest customer balance.** Harbourline Hotels Group owes **10,211.79**” appears after the table. Moving it into the opening would make all three headline figures visible together. |

### Figure checks

Summed `amount_open` across all 43 CSV rows and grouped by `age_band`. Used positive `days_overdue` to check the past-due total independently.

| Figure | Verified |
| --- | ---: |
| Not yet due | 19,521.96 |
| 1–30 days past due | 12,722.96 |
| 31–60 days past due | 5,304.66 |
| 61–90 days past due | 1,414.76 |
| Over 90 days past due (no rows) | 0.00 |
| Undisputed past due | 19,442.38 |
| Disputed, invoice INV-4199, 33 days past due | 1,084.06 |
| Total past due, including disputed | 20,526.44 |
| Total outstanding | 40,048.40 |
| Harbourline Hotels Group, largest customer total | 10,211.79 |
| Harbourline’s share, 10,211.79 ÷ 40,048.40 | 25.5% |
| Harbourline’s oldest open invoice, INV-4141 | 72 days past due |

The 30-day standard terms, the 7-, 21-, 35- and 45-day collection steps, and both hold thresholds (more than 60 days overdue or more than 10% above the credit limit) come from policy sections 2.1, 5.1 and 4.1. The CSV does not identify a currency code.

### Three changes to make

1. Put Harbourline’s balance and share beside the total outstanding and total past due in the opening. Keep the 72-day detail with the hold explanation.
2. Clarify that the day-60 entry in the reminder schedule points to section 4, where the invoice trigger is more than 60 days past due.
3. Add a short calculation note explaining that balances are summed by age band and by customer, with the dispute counted once in the past-due total and Harbourline’s share calculated against total outstanding.
