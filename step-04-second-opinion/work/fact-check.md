# Copperleaf bank summary fact-check

Checked against the current [bank summary](bank-summary.md), the [Step 02 figures](../../step-02-three-deliverables/work/claude/figures.csv) and the [credit and collections policy](../../copperleaf/policies/credit-and-collections-policy.md). Amounts below are in Copperleaf’s local currency.

## Reporting date and amounts

| Summary figure or claim | Source and check |
| --- | --- |
| Monday 2 November 2026 | The reporting date is specified in [goal.md](goal.md). The CSV’s aging agrees with that date. For example, INV-4199 was due 30 September 2026, 33 days before 2 November. |
| 19,521.96 not yet due | Sum of `amount_open` for the 25 rows marked `not yet due` in `figures.csv`. |
| 12,722.96 at 1–30 days past due | Sum of `amount_open` for the 12 rows in the `1-30` band. |
| 5,304.66 at 31–60 days past due | Sum of `amount_open` for the four rows in the `31-60` band. |
| 1,414.76 at 61–90 days past due | The sole row in the `61-90` band is INV-4141 for 1,414.76. |
| 0.00 over 90 days past due | The CSV has no rows with `days_overdue` above 90. |
| 19,442.38 undisputed past due | 12,722.96 + 5,304.66 + 1,414.76 + 0.00 = 19,442.38. |
| 1,084.06 disputed, 33 days past due | INV-4199 for Brickyard Bistro has `amount_open` of 1,084.06, `days_overdue` of 33 and `age_band` of `disputed`. |
| 20,526.44 total past due | 19,442.38 undisputed + 1,084.06 disputed = 20,526.44. Independently, the 18 rows with positive `days_overdue` sum to the same amount. The disputed invoice appears once in that sum. |
| 40,048.40 total outstanding | 19,521.96 not yet due + 20,526.44 past due = 40,048.40. The sum of `amount_open` across all 43 CSV rows also equals 40,048.40. |
| Harbourline Hotels Group has the largest customer balance, 10,211.79 | Grouped all open amounts by customer and ranked the totals. Harbourline’s INV-4207, INV-4238, INV-4161, INV-4193 and INV-4141 sum to 2,852.39 + 2,245.74 + 1,115.12 + 2,583.78 + 1,414.76 = 10,211.79. The next highest customer, Westgate College Catering, owes 7,538.14. |
| Harbourline represents 25.5% of total outstanding | 10,211.79 ÷ 40,048.40 × 100, rounded to one decimal place. |
| Harbourline’s oldest open invoice is 72 days past due and meets the overdue hold trigger | INV-4141 has the highest `days_overdue` among Harbourline’s five open invoices, at 72. That exceeds the threshold in policy §4.1. Customer C001 in [customers.csv](../../copperleaf/customers.csv) has a 25,000 credit limit. Harbourline’s balance is below that limit and the 27,500 balance threshold. The overdue invoice is the basis for the hold trigger described in the summary. |
| Amounts are in Copperleaf’s local currency | The [Copperleaf README](../../copperleaf/README.md) specifies the local-currency convention. The CSV gives amounts without a currency code. |

## Credit and collections policy

| Summary claim | Policy trace |
| --- | --- |
| Standard terms are 30 days from invoice date | §2.1. |
| The first reminder is sent 7 days after the due date | §5.1, day 7. |
| A second reminder and statement are sent at 21 days | §5.1, day 21. |
| Copperleaf calls at 35 days | §5.1, day 35. |
| A final notice signed by the Finance Manager is issued at 45 days | §5.1, day 45, and §11. |
| Reminders pause on disputed invoices until resolved | §§5.2 and 6.2. |
| Follow-up continues on other overdue invoices on the same account | §6.2, with overdue timing in §5.1. |
| The schedule’s day-60 entry refers to the credit-hold rule in section 4 | §5.1, day 60, explicitly refers to §4. The formal invoice threshold in §4.1 is more than 60 days overdue. |
| A hold is triggered if any invoice is more than 60 days overdue or the balance is more than 10% above the credit limit | §4.1 sets out both triggers. |
| A hold requires Finance Manager approval | §4.3. The Credit Controller proposes the hold and the Finance Manager approves it. |
| New deliveries on credit stop while a hold is in place | §4.2. |
| The Finance Manager can lift a hold once the cause is cleared or a written payment plan is agreed | §4.4. |

Checked by Codex, 30 November 2026.
