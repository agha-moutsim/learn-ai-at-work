# Brief 01 — Total credit limits

## Brief

From `copperleaf/customers.csv`, what is the total of all customers’ credit limits? Show the sum.

## Result

The 30 customer credit limits total **198,500** in Copperleaf’s local currency.

| Customer IDs | Addition | Subtotal |
| --- | --- | ---: |
| C001–C010 | 25,000 + 2,500 + 3,000 + 6,000 + 2,500 + 8,000 + 10,000 + 12,000 + 1,500 + 3,000 | 73,500 |
| C011–C020 | 4,000 + 9,000 + 5,000 + 2,000 + 7,000 + 2,000 + 8,000 + 6,000 + 15,000 + 3,000 | 61,000 |
| C021–C030 | 6,000 + 4,000 + 5,000 + 7,000 + 3,000 + 10,000 + 12,000 + 4,000 + 9,000 + 4,000 | 64,000 |
| **Total** | **73,500 + 61,000 + 64,000** | **198,500** |

## Check

Summed the `credit_limit` column directly and checked 30 unique customer IDs. Re-added the three groups and matched the direct sum. The C001 row, Harbourline Hotels Group, shows 25,000. All amounts come from the [current customer list](../../../copperleaf/customers.csv).
