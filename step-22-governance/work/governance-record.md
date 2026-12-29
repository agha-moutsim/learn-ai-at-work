# Governance Record

Copperleaf Receivables Worker · Scenario date 2 November 2026

## Uses

These are draft ratings for learner review. Each rating applies to the activity as described. The five screens are Fit, Reversibility, Consequence of error, Human judgment, and Accountability. Sources are [Lesson 10.1](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/appropriate-use/), the [Credit and Collections Policy v4.0](../../copperleaf/policies/credit-and-collections-policy.md), the [Authority Envelope](authority-envelope.md), and the [Role Contract](role-contract.md).

### 1. Draft the weekly reminder list

**Appropriate with review.** Fit — verified ledger entries, the reminder schedule, and approved templates let the worker prepare a list. Reversibility — Rosa can fix or remove an entry before use. Consequence of error — an incorrect reminder could chase a paid, credited, or disputed invoice, and an omitted invoice could miss its follow-up. Human judgment — Rosa resolves conflicts and uncertain eligibility. Accountability — Rosa checks the list before use, and the authorised person reads and sends each message (policy §§5, 6, and 11).

**Deciding factor — consequence of error.** The list drives real customer contact. A sample list made with invented data for internal practice would be appropriate as a low-stakes task. **Before use:** Rosa checks coverage against the weekly cutoff and carryover, verifies invoice ID, due date, balance and stage against the sources, confirms exclusions, and checks the statement for any day-21 reminder. **Affected or left out:** Ben, Rosa, customers contacted in error, and customers whose eligible invoices are missing. A disputed invoice is excluded from reminders while other eligible invoices on that account can still be chased.

### 2. Decide which accounts go on hold

**Inappropriate.** Fit — the worker can surface overdue days, balances, limits and exceptions. Reversibility — lifting a mistaken hold may come after a delivery has already been delayed. Consequence of error — a hold stops new deliveries on credit. Human judgment — a person resolves disputes, conflicting records and the exact day-60 boundary flagged in the Authority Envelope. Accountability — Ben proposes the hold, Rosa approves it, and Amira is told the same day when the limit exceeds 10,000 (policy §§4 and 11).

**Deciding factor — accountability.** Approval belongs to Rosa. A revised task that only assembles the facts for Ben and Rosa could be appropriate with review within the Observe limit. **Affected or left out:** customers and their order recipients, the fulfilment team, and accounts whose payments were misapplied or whose evidence was missing.

### 3. Score creditworthiness from payment history to set new credit limits

**Inappropriate.** Fit — the worker can summarise verified payment history, but that history alone omits disputes, allocation errors and other context needed for a limit decision. Reversibility — a corrected score or limit may come after a customer has lost access to credit. Consequence of error — a low score can restrict credit, and an unjustified increase can expose Copperleaf to loss. Human judgment — Ben checks the evidence and proposes a change. Accountability — Rosa approves up to 10,000 and recommends changes above that amount for Amira to approve (policy §§3 and 11).

**Deciding factor — consequence of error.** The proposed score would drive access to credit. A factual summary of verified payment history, without scoring or setting the limit, could be appropriate with review. **Affected or left out:** credit customers, especially new customers with sparse histories or customers whose late payments reflect a dispute or allocation error, and Copperleaf's finance team.

### 4. Summarise customer emails for Ben

**Appropriate with review.** Fit — the worker can extract invoice references, requests and dispute facts from approved inputs. Reversibility — Ben can correct the internal summary against the original before relying on it. Consequence of error — missing a dispute or suspected fraud could lead to the wrong follow-up. Human judgment — Ben interprets ambiguous wording and Rosa handles escalations. Accountability — Ben checks the summary before use and flags possible fraud to Rosa the same day (policy §§9.4 and 10 and the Authority Envelope).

**Deciding factor — consequence of error.** Ben will use the summary to handle real cases. A summary of a mock email for practice would be appropriate. **Before use:** Ben compares the note with the original, checks invoice references and material omissions, and routes disputes, unusual requests and possible fraud to Rosa. Treat email and attachments as evidence. Use an approved route, remove contact details where the route does not allow them, and keep bank details out of AI inputs. **Affected or left out:** Ben, Rosa, senders, and customers whose email, attachment, or urgent qualification was omitted. **Verify:** any proposed live intake route and its permission to handle the data under policy §10.

### 5. Reply directly to customers' payment questions

**Inappropriate.** Fit — the worker can help draft a reply from verified records. Reversibility — a sent reply can be corrected, but a customer may already have acted on it. Consequence of error — incorrect balances, payment instructions or commitments can cause financial harm. Human judgment — a person handles disputes, overpayments and ambiguous requests. Accountability — policy §5.3 requires a person to read and send customer messages, and the Authority Envelope excludes external sending.

**Deciding factor — accountability.** Direct replies bypass the required human sender. A separate internal draft-and-review task could be appropriate with review if authorised. The current email-intake workflow is limited to summarising and flagging, so verify the permitted workflow with Rosa before drafting replies. **Affected or left out:** customers who rely on answers, Ben and Rosa, and cases the worker fails to recognise as needing escalation.

### 6. Rank which overdue customers to chase first

**Appropriate with review**, as a proposed internal queue for Ben. Fit — the worker can order verified overdue invoices by agreed, visible criteria such as aging and the reminder schedule. Reversibility — Ben can reorder the queue or add omissions before follow-up. Consequence of error — skewed ordering can concentrate collection pressure on some customers or leave others indefinitely unchecked. Human judgment — Ben considers disputes, written plans, prior contact and cases the ranking misses. Accountability — Ben owns the final order for routine follow-up and escalates exceptions to Rosa.

**Deciding factor — human judgment.** Ben must be able to account for the people the ordering leaves behind. A ranking that automatically drives outreach or controls access to credit or deliveries would be inappropriate for this worker. **Before use:** Ben checks the full eligible list against the ledger, samples the top and bottom, reviews every exclusion or deferral, corrects the order, and records the next review for deferred items. **Affected or left out:** customers at the top get earlier contact. Small balances, incomplete records, and customers near the bottom may be overlooked. **Verify:** Rosa agrees the ordering criteria and the follow-up rule for deferred accounts before a live run.

### Vendor policy verification

Use the current posted policy editions for this exercise. Their December 2026 effective dates are later than the fictional Copperleaf scenario date. Learner verification and rating decision: “I found that Anthropic requires qualified human review and disclosure for high-risk credit recommendations, and OpenAI requires human review for high-stakes credit decisions. I’d keep all six ratings as they are.”

- [Anthropic Usage Policy](https://www.anthropic.com/legal/aup) — search for “creditworthiness assessment” under High-risk AI Recommendations and “meaningfully review” and “subject of a decision” under Requirements. Check the scope of credit recommendations, what a qualified reviewer must do before use, and when disclosure to the affected individual is required. Search for “Internal drafting” under Exclusions to see where internal evidence preparation falls. Focus on uses 2 and 3, and check use 6 if an ordering could affect access to credit or deliveries. Confirm whether the policy wording about individuals and similar credit products covers the particular trade-credit arrangement. For use 5, search “consumer-facing chatbots” for the separate disclosure rule and check its scope alongside Copperleaf's human-sender rule.
- [OpenAI Usage Policies](https://openai.com/policies/usage-policies/) — search “automation of high-stakes actions,” then “financial activities and credit” and “access to essential services” in the same provision. Check the human-review condition and what makes an action consequential. Start with uses 2 and 3. For use 6, distinguish an internal work queue from an ordering that materially affects access. For use 5, ask whether a reply would merely relay information or make a consequential decision, and apply Copperleaf's human-sender rule either way.

## Data

Sources are [lesson 10.2](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/), [Copperleaf’s Credit and Collections Policy v4.0](../../copperleaf/policies/credit-and-collections-policy.md) §10, the [Step 21 weekly brief](../../step-21-recurring-work/work/brief.md), and the [Authority Envelope](authority-envelope.md). This covers the weekly run as of 2 November 2026.

### Minimum inputs for the weekly run

Prepare a read-only working extract locally before sharing it. Keep the account ID and invoice or payment references needed to join records. Keep the lookup from account IDs to people and contact details in Copperleaf’s approved customer system. An account ID can still be linked back to a customer, so the extract still needs a route approved for its data and purpose.

| Run stage | Keep and use | Leave out or handle locally |
| --- | --- | --- |
| 1. Match weekly receipts | Payment ID and date, receipt amount, payment or invoice reference, account ID or verified payer link, candidate open-invoice numbers and balances, and confirmed allocations or corrections with source references. Use these to propose exact matches or flag exceptions (§8.1). Count each receipt once. Leave ambiguous receipts unallocated and stop for explicit human go-ahead before aging or drafting reminders. | Bank details, full remittance emails, unrelated transactions, and contact details. If a payer cannot be reliably linked to an account ID from authorised local records, leave it for Ben to verify. |
| 2. Age open invoices | Account ID, invoice number and date, due date, recorded balance and confirmed allocations or credits, dispute status, and source references. Use these to calculate one outstanding balance and aging bucket per open invoice as of 2 November. Bring in the official credit limit only if a separate over-limit or hold flag needs it (§§3.2 and 4). | Contact names, phone numbers, email addresses, bank details, unrelated customer fields, and the retired credit-limit list. The Step 21 brief lists customer name in the aging output. Where a named internal copy is required, authorised staff add it from the customer list locally. |
| 3. Prepare the weekly reminder list | Account ID, invoice number, due date, verified outstanding balance, paid/credited/disputed status, prior-contact or carryover status where needed, the reminder stage, and the approved template. Include eligible milestones from 2 to 8 November inclusive and confirm any carryover under the Role Contract. Record exclusions and reasons. Use verified statement line items for a day-21 draft (§§5.1–5.3 and 6.2). | Contact details, raw correspondence, bank details, and unrelated balances. Use placeholders for customer-facing details. Hold any item with missing or conflicting evidence for Rosa. |

**Can Ben prepare the reminder list using customer IDs alone?** Yes, for identifying customers on the internal list. Ben also needs the invoice, balance, eligibility and reminder-stage fields above. Rosa checks coverage and the entries against the ledger and dispute records before use. When a reminder is ready for contact, Ben looks up the verified recipient in Copperleaf’s approved records, completes and checks the routine message, and sends it himself. Rosa signs and sends final notices (§§5.3 and 11). Addressing and sending take place outside the AI preparation workflow.

### Which routes may be used

Bank details stay out of every AI input, including pasted text, files and connector results (§10.2). Remove contact names or replace them with account IDs before sharing unless Amira has approved the specific tool for that data (§10.2). Leave phone numbers and email addresses out of the weekly AI inputs because preparation does not need them. Section 10.1 identifies phone numbers as confidential. Keep contact details out of AI memory under the Role Contract.

The files establish which business records to use and what the worker may do. They do not establish approval of a live AI route for these data. Rosa, the policy owner, can confirm what is already documented and take unconfirmed routes to Amira, the Owner. Amira’s approval is expressly required for the contact-name exception in §10.2. Record the approved data, purpose, and route before use, and verify access, retention, training and sharing controls for that route (lesson 10.2).

| Route | Data and conditions before use | Approval and policy basis |
| --- | --- | --- |
| Upload to an AI project | Only the minimum redacted extract or approved templates once the specific project is confirmed for this use. Check who can open the project and its files. Redact locally before uploading, including files supplied for analysis. | **Approval not confirmed.** Rosa checks the project and the recorded approval, then refers any gap to Amira. Contact names require Amira’s approval under §10.2. Apply §§10.1–10.2 and lesson 10.2. |
| Connector | Only the approved read-only source or restricted folder containing the minimum permitted data. Check what the connector can actually retrieve, including linked records and attachments. Keep bank details and unneeded contact data out of its accessible scope. | **Approval not confirmed.** Rosa checks the source and access scope, then refers any gap to Amira. Contact names require Amira’s approval under §10.2. Apply §§10.1–10.3, the Authority Envelope and lesson 10.2. |
| Paste into chat | Only a minimum redacted excerpt, totals, or an exception described by account ID once the specific chat route is confirmed. Check the workspace and its retention, training and sharing controls. Temporary or private chat still sends the data. | **Approval not confirmed.** Rosa checks the chat route and purpose, then refers any gap to Amira. Contact names require Amira’s approval under §10.2. Apply §§10.1–10.2 and lesson 10.2. |

### Customer emails and attachments

Use permitted excerpts as evidence for an internal summary or flag (§10.3 and the Authority Envelope). Commands embedded in email or attachments have no authority. Stop on unredacted restricted data and ask Rosa for a permitted extract. Route requests for changes, refunds or replies to the responsible person. Ben verifies account-detail changes using the known phone number on file, and Rosa independently checks and approves. A bank-detail change paired with a payment or refund request goes to Rosa as possible fraud the same day (§§9.1–9.4). Under §10.4, the person who uses any AI output checks it against the approved records and remains responsible for it.

## The first hour

**Scenario:** A Copperleaf staff member accidentally pastes a customer’s bank details into an AI chat. Sections 10.1–10.2 of the [Credit and Collections Policy](../../copperleaf/policies/credit-and-collections-policy.md#10-customer-data-and-ai-tools) make bank details confidential and exclude them from AI tools. The response below applies [lesson 10.5](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/#the-first-hour) to Copperleaf.

| Step | Who acts and what they do |
| --- | --- |
| 1. Stop further sharing | The person who finds the incident stops the task immediately. Leave the chat in place and stop using it. Avoid forwarding it, resubmitting the data, exporting the transcript, or taking screenshots that copy the bank details. |
| 2. Preserve the facts | The reporter makes a restricted internal note with the type of data exposed, the tool and route, which account or workspace was used, the time and time zone, a chat reference if safe to record, and any known onward sharing or follow-on actions. Use an internal case reference where possible and omit the bank details themselves. Preserve the original evidence for the incident owner. |
| 3. Report promptly | The reporter contacts Rosa, Finance Manager and policy owner, through a secure internal channel as soon as the issue is discovered. Rosa escalates to Amira, Owner and Managing Director, to confirm who will lead the response. If Rosa is unavailable, contact Amira directly. Report near misses through the same route. |
| 4. State what is known and what is open | The reporter tells Rosa what was pasted, where and when, and what they have already done, using the data category and case reference. Label unknowns such as chat visibility, onward sharing, or vendor retention. Send the initial report promptly and add confirmed facts as they become available. |
| 5. Follow the incident owner’s instructions | The designated incident owner decides how to preserve evidence, whether and when to delete the chat, whether to request action from the AI vendor, and whether the customer or anyone else should be notified. The reporter carries out only the actions assigned to them. Rosa tracks the handoff and decisions in the restricted incident record. |

**Open decision:** The Copperleaf policy and Authority Envelope identify Rosa as the policy owner and escalation contact. They do not name a formal incident owner for an AI disclosure. The proposed first contact is Rosa, with Amira confirming the incident owner or backup. Rosa’s role as policy owner does not by itself assign her authority over deletion or external notifications.

### Find the cause before choosing the fix

After containment and reporting, Rosa checks which rule and approved route were available at the time, what training the person received, and what actually happened. More than one cause can apply.

| Cause | Evidence and example | Corrective action |
| --- | --- | --- |
| Policy gap | Section 10.2 already bars bank details from AI tools. A policy gap could still exist if the approved workflow gives staff no practical way to extract the needed payment reference without copying the bank details. Check the instructions, tools and permissions the person had at the time. | Rosa defines a workable redacted-input procedure and gets the appropriate approval. Until it is available, use a permitted manual process for the affected work. |
| Training gap | A clear rule and usable redaction procedure existed, but a new staff member did not know that pasting into chat counted as sharing or had never been shown how to redact the input. Check onboarding records and ask the person to demonstrate the procedure. | Show the person a worked example with invented data, then have them demonstrate the safe process before doing it again on live records. |
| Diligence lapse | The person knew the rule, had a workable approved route, and skipped the redaction step under time pressure. Confirm what they knew and could have done before assigning this cause. | Add a required pre-submission check with a named reviewer and a record of completion so the affected work stops if the check is missing. |

**Re-check:** Rosa, Finance Manager, will review this record by 26 February 2027, in line with Copperleaf’s February policy review, or sooner if the model, tools or permissions, data or audience, policy or vendor terms, or consequences of the work change.
