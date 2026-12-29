# Check of customers-for-analysis.csv

Checked on 29 December 2026 with the work-checker skill. The code reports were saved as generated.

**What I checked:** The reduced customer CSV against `copperleaf/customers.csv` using `customer_id`, across all customer rows. The comparison also checked credit limit, type, payment terms and account status. No as-of filter was needed.
**How the files reached the code:** The checker ran in the learner’s local checkout.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [Customer comparison](checker-de-identified.md) | 0 |
| [Extract inspection](checker-de-identified-inspect.md) | 0 |

The comparison shows 30 rows on each side and 30 matching customer IDs. The inspection lists the five requested columns.

## 2. Claude's review: leads to check yourself

- [ ] **Check the reduced file for identifying text.** Lesson 10.2 says, “Check free-text fields.” Search the reduced CSV for `@`, `Harbourline` and `Westgate`. [Lesson 10.2, How do you cut a file down before it goes in?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/#how-do-you-cut-a-file-down-before-it-goes-in)
- [ ] **Check the untouched source.** The removal note says “was left unchanged.” Open the original CSV and confirm its names and emails are still present. [Removal note](de-identify-check.md)
- [ ] **Keep the account-ID lookup under Copperleaf’s control.** Lesson 10.2 says, “Keep the linking list outside the AI tool.” Check that anyone using the extract can link it through the authorised records. [Lesson 10.2](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

## 3. Not checked

The code reports do not document the learner’s Ctrl+F searches, the learner’s inspection of the original, or approval of an AI route.

## 4. Your decisions

- [ ] Review the row and column check, search the reduced CSV, and check the original. Use `Log:` to record the three checks, then give the results in your own words.
