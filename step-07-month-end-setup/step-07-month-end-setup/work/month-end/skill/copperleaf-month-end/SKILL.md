---
name: copperleaf-month-end
description: Build and check Copperleaf’s draft month-end receivables report for a specified run date.
---

1. Read `work/month-end/instructions.md`.
2. Run `python build_report.py YYYY-MM-DD` from `work/month-end`, replacing the date with the requested run date. If the Copperleaf inputs are in a separate checkout, add `--copperleaf "path/to/copperleaf"`.
3. Open `october-report.md`. Check that the five aging bands plus the disputed total equal total open and that the listed unallocated payments sum to their stated total.
4. List the unallocated payments and any items that need a person, including disputes, hold approvals, final notices, and failed checks.
5. Stop with the draft and review list. Never send the report or any message.
