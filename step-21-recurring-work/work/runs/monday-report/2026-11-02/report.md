# Copperleaf Monday aged-debt report — simulated draft

Run date: 2026-11-02  
Policy version: 4.0

Inputs
- Step 21 Monday job sheet, case file, weekly brief, review contract, Authority Envelope and approved KSoR.
- `step-07-month-end-setup\step-07-month-end-setup\work\month-end\instructions.md`
- `copperleaf\invoices.csv`
- `copperleaf\payments-week-44.csv`
- `copperleaf\customers.csv`
- `copperleaf\policies\credit-and-collections-policy.md`
- `step-07-month-end-setup\step-07-month-end-setup\work\month-end\corrections.csv`

**Total open: 39,552.94**

## Aging

- Not yet due: 19,521.96
- 1–30: 12,227.50
- 31–60: 5,304.66
- 61–90: 1,414.76
- Over 90: 0.00
- Disputed total: 1,084.06
  - INV-4199: 1,084.06

## Unallocated payments

Total: 5,087.91

- PAY-9040 | 2026-10-26 | Quarry Lane Café | 152.91 | INV-4122
- PAY-9035 | 2026-10-27 | Bluebell Tea House | 50.49 | INV-4247
- PAY-9041 | 2026-10-27 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211
- PAY-9036 | 2026-10-28 | Station Square Kiosks | 401.05 | INV-4242
- PAY-9038 | 2026-10-29 | Westgate College Catering | 2,838.61 | INV-4256 INV-4197
- PAY-9042 | 2026-10-29 | Little Fern Café | 212.40 | INV-9999
- PAY-9039 | 2026-10-30 | Sunny Side Diner | 792.45 | INV-4215

## Five largest balances

| Customer | Open balance | Credit limit |
| --- | ---: | ---: |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 |
| Westgate College Catering | 7,538.14 | 15,000.00 |
| The Lantern Room | 6,484.91 | 7,000.00 |
| Maple Court Care Home | 2,417.84 | 7,000.00 |
| Saltmarsh Inn | 2,157.01 | 10,000.00 |

## Credit hold candidates under policy 4.1

- Harbourline Hotels Group (10,211.79 open, 25,000.00 limit). INV-4141 (72 days overdue)

## Final-notice stage (45–59 days overdue)

| Invoice | Customer | Days overdue | Open balance |
| --- | --- | ---: | ---: |
| INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 |

## Roll-forward and reviewer handoff

- Open before receipts: 65,832.94
- Deductions for report purposes: 26,280.00
- Receipt file total: 31,367.91
- Riverside PAY-9037: Ben confirmed 495.46 against INV-4220. Counted once, with no remaining open balance.
- Ben reviews the unallocated receipts. Rosa verifies the ledger postings for PAY-9035, PAY-9036 and PAY-9038 before any live use. The corrected Step 9 basis leaves those three receipts fully unallocated. Rosa's subsequent directions are in the case file.
- Nearest invoice to the overdue hold threshold without crossing it: INV-4161 (58 days overdue). Rosa resolves any exactly-day-60 exception under policy §§4.1 and 5.1.
- Highest balance relative to its limit without crossing the over-limit hold threshold: The Lantern Room (92.6% of credit limit).
- Draft for internal review. Ben retains allocations, and Rosa retains hold and release decisions.

## Open-invoice detail

| Invoice source ID | Customer ID | Due date | Days overdue | Aging band | Open balance |
| --- | --- | --- | ---: | --- | ---: |
| INV-4141 | C001 | 2026-08-22 | 72 | 61–90 | 1,414.76 |
| INV-4161 | C001 | 2026-09-05 | 58 | 31–60 | 1,115.12 |
| INV-4193 | C001 | 2026-09-25 | 38 | 31–60 | 2,583.78 |
| INV-4196 | C009 | 2026-09-26 | 37 | 31–60 | 210.07 |
| INV-4197 | C019 | 2026-09-27 | 36 | 31–60 | 1,395.69 |
| INV-4199 | C004 | 2026-09-30 | 33 | Disputed | 1,084.06 |
| INV-4206 | C009 | 2026-10-04 | 29 | 1–30 | 129.15 |
| INV-4207 | C001 | 2026-10-04 | 29 | 1–30 | 2,852.39 |
| INV-4217 | C030 | 2026-10-14 | 19 | 1–30 | 341.14 |
| INV-4221 | C024 | 2026-10-17 | 16 | 1–30 | 1,487.44 |
| INV-4224 | C019 | 2026-10-18 | 15 | 1–30 | 3,037.99 |
| INV-4231 | C019 | 2026-10-24 | 9 | 1–30 | 941.00 |
| INV-4234 | C025 | 2026-10-25 | 8 | 1–30 | 187.61 |
| INV-4237 | C005 | 2026-10-28 | 5 | 1–30 | 202.72 |
| INV-4238 | C001 | 2026-10-28 | 5 | 1–30 | 2,245.74 |
| INV-4242 | C018 | 2026-10-30 | 3 | 1–30 | 281.05 |
| INV-4245 | C025 | 2026-10-31 | 2 | 1–30 | 521.27 |
| INV-4247 | C016 | 2026-11-04 | -2 | Not yet due | 100.99 |
| INV-4251 | C026 | 2026-11-06 | -4 | Not yet due | 818.52 |
| INV-4256 | C019 | 2026-11-08 | -6 | Not yet due | 1,442.92 |
| INV-4262 | C015 | 2026-11-12 | -10 | Not yet due | 1,245.69 |
| INV-4265 | C018 | 2026-11-14 | -12 | Not yet due | 474.49 |
| INV-4266 | C019 | 2026-11-15 | -13 | Not yet due | 720.54 |
| INV-4268 | C017 | 2026-11-18 | -16 | Not yet due | 471.09 |
| INV-4269 | C005 | 2026-11-18 | -16 | Not yet due | 429.66 |
| INV-4270 | C018 | 2026-11-19 | -17 | Not yet due | 522.36 |
| INV-4271 | C002 | 2026-11-19 | -17 | Not yet due | 431.80 |
| INV-4272 | C015 | 2026-11-20 | -18 | Not yet due | 1,614.43 |
| INV-4273 | C010 | 2026-11-20 | -18 | Not yet due | 412.23 |
| INV-4274 | C005 | 2026-11-21 | -19 | Not yet due | 537.74 |
| INV-4275 | C007 | 2026-11-21 | -19 | Not yet due | 2,157.01 |
| INV-4276 | C028 | 2026-11-22 | -20 | Not yet due | 596.28 |
| INV-4277 | C014 | 2026-11-25 | -23 | Not yet due | 208.04 |
| INV-4278 | C025 | 2026-11-25 | -23 | Not yet due | 607.15 |
| INV-4279 | C015 | 2026-11-25 | -23 | Not yet due | 1,974.83 |
| INV-4280 | C024 | 2026-11-26 | -24 | Not yet due | 930.40 |
| INV-4281 | C006 | 2026-11-26 | -24 | Not yet due | 773.13 |
| INV-4282 | C015 | 2026-11-27 | -25 | Not yet due | 360.92 |
| INV-4283 | C004 | 2026-11-27 | -25 | Not yet due | 796.19 |
| INV-4284 | C015 | 2026-11-28 | -26 | Not yet due | 1,289.04 |
| INV-4285 | C010 | 2026-11-29 | -27 | Not yet due | 236.74 |
| INV-4286 | C005 | 2026-11-29 | -27 | Not yet due | 369.77 |
