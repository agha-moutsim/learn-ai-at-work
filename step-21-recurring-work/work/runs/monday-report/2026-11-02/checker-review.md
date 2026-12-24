# Review of the simulated Monday aged-debt report

Checked locally for the 2 November 2026 cutoff against the [corrected Step 9 report](../../../../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/october-report.md). The work-checker self-test passed in UTF-8 mode. The [figures output](checker-report.md) is saved unedited.

## Control totals and bands

| Figure | Corrected Step 9 | Monday run | Difference |
| --- | ---: | ---: | ---: |
| Total open | 39,552.94 | 39,552.94 | 0.00 |
| Not yet due | 19,521.96 | 19,521.96 | 0.00 |
| 1–30 | 12,227.50 | 12,227.50 | 0.00 |
| 31–60 | 5,304.66 | 5,304.66 | 0.00 |
| 61–90 | 1,414.76 | 1,414.76 | 0.00 |
| Over 90 | 0.00 | 0.00 | 0.00 |
| Disputed total | 1,084.06 | 1,084.06 | 0.00 |
| Unallocated receipts | 5,087.91 | 5,087.91 | 0.00 |

The receipt file totals 31,367.91. The report deductions of 26,280.00 plus held receipts of 5,087.91 tie to that total. Starting open balances of 65,832.94 less those deductions tie to 39,552.94.

## Checker exceptions

- [ ] 26,280.00 in the document doesn't match any figure, total or group total in the checked files Derived from the opening invoice ledger or eligible receipt deductions in the roll-forward above.

## Review leads

- The corrections CSV row for PAY-9037 says “Confirmed by phone.” The evidence replay finds one deduction for INV-4220, which is absent from the open-invoice detail.
- The invoice ledger records INV-4199 as “Disputed.” The report includes it separately and omits it from final-notice candidates.
- The case file says “Rosa verifies what was actually posted.” Keep this comparison on the corrected Step 9 basis when reviewing the affected receipts.

The run was simulated locally. The learner records the review decision.
