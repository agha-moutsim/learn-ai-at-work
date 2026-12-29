# Step 22 pre-commit review

Checked on 29 December 2026 in the local checkout. This review uses the Core path recorded in [NOTES.md](../NOTES.md). The checker report is saved separately as generated. [Step 22 README](../README.md) · [Code report](step-check.md)

## 1. What the code found

The checker found every file in the README’s deliverable list. It found eight check-log rows, with zero blank results, and verified both de-identification report seals. It raised one exception:

- [ ] **`NOTES.md`: Check yourself scores isn't filled in (layout in docs/notes-template.md).** The checker expects rows for scores by exam domain. The notes record the learner’s observation, “It only showed my overall score of 8/10,” and completion of the flashcards. Domain scores and any domain-specific rereading are unavailable from the result the learner saw. [NOTES.md, Check yourself](../NOTES.md#check-yourself-on-my-own-without-ai)

## Claude's review: leads to check yourself

### Check it

- [ ] **Uses rated — evidence found for ratings and source-page review.** The [Governance Record, Uses](governance-record.md#uses) lists six uses with all five screens and a deciding factor. The vendor-check row says “I used Ctrl+F on the Anthropic and OpenAI policy pages to check the rules.” The files preserve the search terms and the learner’s findings. The README asks for the quoted policy sentences as evidence, and the record has search phrases and a summary. [Check log](my-checks.md) · [README, instruction 2](../README.md#do-it-with-claude)
- [ ] **Restricted data — evidence found for the written rule and the checked extract.** The Data section says “Bank details stay out of every AI input.” The learner’s searches are logged. Live inputs and route approvals cannot be confirmed from the saved settings observations. [Governance Record, Data](governance-record.md#data) · [Check log](my-checks.md)
- [ ] **De-identification — evidence found.** The comparison shows “Keys in both” as 30. The learner recorded “Ctrl+F found none of @, Harbourline, or Westgate in the reduced CSV,” and confirmed that the source retained names and emails. [Comparison](checker-de-identified.md) · [Inspection](checker-de-identified-inspect.md) · [Check log](my-checks.md)
- [ ] **Knowledge owners and takedown — owner evidence found.** The Role Contract says “Rosa, Finance Manager, owns and approves all five concepts.” The concept headers name Rosa. A path to take down every served copy is absent because instruction 5 was skipped on the Core path. The README’s general checklist still asks for this evidence. [Role Contract, What it works with](role-contract.md#what-it-works-with) · [README, Core path and Check it](../README.md#check-it)
- [ ] **Outward signers — evidence found for stated roles.** The Authority Envelope says “Ben handles routine follow-up within policy. Rosa signs and sends final notices.” The complete output-by-output signer and access list belongs to instruction 6, optional on the Core path. [Authority Envelope, external-release row](authority-envelope.md#how-to-read-the-table)
- [ ] **Bank policy factual support — evidence found in the format the learner chose.** The same-page table provides “Source file and section” for each of five points. The learner recorded “All five claims were supported by the cited sources.” The README’s default format also asks for verbatim excerpts. The learner chose file-and-section references, so the excerpt format is absent. [Bank policy, Fact-check list](ai-policy-for-the-bank.md#fact-check-list) · [Check log](my-checks.md)

### Submission checklist

- [ ] **Governance Record — evidence found for the Core path content and review date.** “Uses,” “Data,” and “The first hour” are present. The Re-check line names Rosa and 26 February 2027. The six-section checklist wording does not match the Core path instruction to skip 5 and 6. [Governance Record](governance-record.md) · [README](../README.md)
- [ ] **Reduced CSV and removal note — evidence found.** The inspection lists `customer_id`, `type`, `credit_limit`, `payment_terms_days`, and `account_status`. The note explains the three removals. [Inspection](checker-de-identified-inspect.md) · [Removal note](de-identify-check.md)
- [ ] **Bank policy with fact-check list — evidence found.** It is marked “Draft for approval” and includes the same-page source table. Its Before sending line leaves live data routes and incident leadership for Amira to confirm. [Bank policy](ai-policy-for-the-bank.md)
- [ ] **Check log — evidence found.** Eight rows have results. The learner’s capstone result on the brief says it “doesn’t name anyone.” [Check log](my-checks.md)
- [ ] **Claude settings — evidence found as learner observations.** The file records “Help Improve our AI models is Off,” memory generation on, no connectors, and no shared chats found. Use account memory was not visible. [Settings check](settings-check.md)
- [ ] **Draft 9 — evidence found.** The contract starts “Draft 9 · 29 December 2026.” The Change log records “Rosa (approval pending),” and What bounds it links the Governance Record. [Role Contract](role-contract.md#change-log)
- [ ] **Learner verification — evidence found for both vendor pages, the three CSV checks, and the bank policy’s source references.** The log preserves how each was checked and the learner’s result. Full vendor quotations and bank source excerpts are absent as described above. [Check log](my-checks.md)
- [ ] **Route and hours — evidence found.** “Route: Core path” and “Hours: in class 0 · at home about 3 · total 3.” [NOTES.md](../NOTES.md)
- [ ] **Prompts — partial evidence.** The notes name the prompt topics and include the learner’s bank-policy revision, “the fact-check list belongs on the same page.” They contain summaries of the prompts. The full prompt text is absent. App comparison was optional on this route. [NOTES.md, Prompts I worked on](../NOTES.md#prompts-i-worked-on)
- [ ] **Capstone checkpoint 2 — evidence found.** The plan has a Gaps section, including “Stage 1 approval is unnamed” and the reminder schedule effective-date issue. Both checks have results in the Step 22 log. The gaps are for checkpoint 3. [Capstone plan, Gaps](../../step-24-capstone/work/capstone-plan.md#gaps) · [Check log](my-checks.md)
- [ ] **Check yourself — overall result found; domain breakdown missing.** The learner reports that the quiz only showed 8/10 overall. Keep that result as reported and add domain scores only if the quiz actually supplies them. [NOTES.md, Check yourself](../NOTES.md#check-yourself-on-my-own-without-ai)
- [ ] **Reflection — evidence found.** All three learner answers are present. For example, “The hardest part was rating the credit-related uses.” [NOTES.md, Reflection](../NOTES.md#reflection)
- [ ] **Commit and push — pending.** The pre-commit working-tree check found changes in Step 22 and the requested Step 24 capstone plan. [README, Keep it](../README.md#keep-it)

## 3. Not checked

The files do not establish live route approval, formal incident ownership, or that any bank-facing policy has been approved for release. The review checked the saved learner observations and local evidence.

## 4. Your decisions

- [ ] Keep the overall quiz result as shown. If domain scores become available, record them and rerun the checker.
- [ ] Decide whether to save the full prompts in NOTES.md and add excerpts if submitting against the README’s literal evidence checklist. The same-page fact-check table already records file and section references.
- [ ] Review the changes in GitHub Desktop. Keep the capstone gaps open for Step 23.
