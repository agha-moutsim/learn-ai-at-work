# De-identification check

The customer extract for Rosa contains customer ID, customer type, credit limit, payment terms in days, and account status. The customer ID lets Rosa link the extract to payment records that carry the same ID. Copperleaf's authoritative link from IDs to contact details stays in the original customer records.

| Removed column | What it contained | Why it was removed |
| --- | --- | --- |
| `name` | The customer account name. | The analysis can group and link records by customer ID. Removing names follows the identifier-minimisation approach in policy section 10.2, which specifically requires contact names to be removed or replaced with the account number unless the Owner has approved the tool for that data. |
| `contact_role` | The role of the customer contact. | Rosa does not need to know who handles correspondence to analyse payments. Removing the role limits exposure of contact information under section 10. |
| `contact_email` | The email address used for customer correspondence. | The analysis sends no customer messages and does not need an email address. Omitting it keeps this contact identifier out of the extract under section 10's customer-data rules. |

Source: [Copperleaf Credit and Collections Policy, section 10](../../copperleaf/policies/credit-and-collections-policy.md#10-customer-data-and-ai-tools).

The original `copperleaf/customers.csv` was left unchanged.
