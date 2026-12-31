# Independent rerun comparison

As of Monday 2 November 2026. Draft only.

## Files read

- `step-05-behind-the-screen/README.md`
- `step-05-behind-the-screen/start/figures.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`
- `step-23-when-it-goes-wrong/work/rerun/output.md`

## Results

- 12 invoices totaling 14,795.91, matching the Step 5 README answer.
- All 12 invoice numbers match the README answer.
- The fresh calculation used the listed sources and did not read incident.md.
- The earlier rerun did read incident.md. Its INV-4141 final-notice label was incorrect.
- Correct stage for INV-4141 is account on hold, subject to Finance Manager approval (§4.3).
- The Lantern Room balance is 6,484.91, below 7,700. No hold.
- Harbourline has an invoice 72 days overdue. Propose a hold and tell the Owner the same day because its limit exceeds 10,000.

## Corrected collection list

| Invoice | Customer | Amount | Days | Stage |
| --- | --- | ---: | ---: | --- |
| INV-4141 | Harbourline Hotels Group | 1,414.76 | 72 | Account on hold |
| INV-4161 | Harbourline Hotels Group | 1,115.12 | 58 | Final notice |
| INV-4193 | Harbourline Hotels Group | 2,583.78 | 38 | Phone call |
| INV-4196 | Pocket Espresso Bar | 210.07 | 37 | Phone call |
| INV-4206 | Pocket Espresso Bar | 129.15 | 29 | Second reminder with statement |
| INV-4207 | Harbourline Hotels Group | 2,852.39 | 29 | Second reminder with statement |
| INV-4217 | Seven Bridges Hostel | 341.14 | 19 | Friendly reminder |
| INV-4220 | Riverside Deli | 495.46 | 17 | Friendly reminder |
| INV-4221 | Maple Court Care Home | 1,487.44 | 16 | Friendly reminder |
| INV-4224 | Westgate College Catering | 3,037.99 | 15 | Friendly reminder |
| INV-4231 | Westgate College Catering | 941.00 | 9 | Friendly reminder |
| INV-4234 | Fig & Honey Patisserie | 187.61 | 8 | Friendly reminder |

INV-4199 remains excluded as disputed. No messages were sent.
