# Copperleaf Receivables Worker architecture

| Layer | Verb | What it is in the bootcamp today | App | Folder or project | File or location in the app | Copperleaf rents or owns |
| --- | --- | --- | --- | --- | --- | --- |
| Channels | connect | The internal chat where Rosa and Ben give the worker instructions and ask about its work. | ChatGPT | Copperleaf Receivables project | Main project chat, stored as a ChatGPT thread. | Rents from OpenAI |
| Runtime | executes | A ChatGPT session runs staff-started receivables tasks. The [role contract](role-contract.md) records the Claude pilot choice. | ChatGPT | Copperleaf Receivables project | The active ChatGPT session. | Rents from OpenAI |
| Memory | remembers | ChatGPT has Copperleaf context in this Step 16 thread. Saved memory in ChatGPT and Claude has not been verified. Allow report preferences, lessons from past runs, and pointers to approved records. If memory conflicts with policy, the approved KSoR wins. | ChatGPT and Claude | Copperleaf project or user account, depending on settings | Vendor-managed chat history and memory settings. See the memory notes below. | Rents from OpenAI or Anthropic |
| KSoR | knows | Credit and Collections Policy v4.0, the single approved source. Rosa (Finance Manager) owns it. Amira (Owner and Managing Director) approved it on 20 February 2026. It took effect on 1 March 2026. | GitHub checkout | `copperleaf/policies/` | [credit-and-collections-policy.md](../../copperleaf/policies/credit-and-collections-policy.md) | Owns |
| SSoR | tracks | Work status lives across shared files. The repo has no single governed case history per matter for these examples. See the SSoR notes below. | Local Git checkout | Month-end work folder, Step 04 start folder, and copperleaf/ | corrections.csv, rosas-decisions.md, invoices.csv, and the Brickyard dispute email | Copperleaf owns the records |
| DSoR | acts | No governed write path to live systems is documented. The worker reads staged exports, runs approved calculations, and saves internal drafts. Rosa or Ben checks the output before use. Authorized staff carry out any real action themselves. | ChatGPT and local finance files | copperleaf/, step-16-architecture/work/, and step-15-operating-rhythm/work/rhythm-run/ | [Role Contract](role-contract.md) and [weekly run record](../../step-15-operating-rhythm/work/rhythm-run/record.md) | Copperleaf owns the records and approval process. The automated layer is absent. |

The layer names and verbs follow [The AI Agent Factory, §4.1, “Six layers, six verbs”](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/five-layers/).

## KSoR policy inventory

- **Policy summaries and excerpts.** [credit-policy-summary.md](../../step-10-markdown/work/credit-policy-summary.md) and [chatgpt-summary.md](../../step-10-markdown/work/chatgpt-summary.md) summarize v4.0. [policy-check.md](../../step-10-markdown/work/policy-check.md) quotes and checks sections. Step 02 repeats key rules in its [README](../../step-02-markdown/README.md) and records the summary comparison in [NOTES.md](../../step-02-markdown/NOTES.md).
- **Working instructions and skills.** The [reminder-drafting skill](../../step-06-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md) applies the reminder rules. The month-end [instructions](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/instructions.md), [skill](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md), and [report script](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/build_report.py) apply selected rules to that workflow. The [Step 08 README](../../step-08-shared-worker/README.md) gives the draft-only project instruction. The live ChatGPT project instructions are outside the repo and were not verified.
- **Role Contract copies.** The contracts in [Step 14](../../step-14-role-contract/work/role-contract.md), [Step 15](../../step-15-operating-rhythm/work/role-contract.md), and [Step 16](role-contract.md) restate selected rules as limits on the worker's role.
- **Superseded rules.** Appendix A of the approved policy records the changes from v3.2. The [2025 credit-limit sheet](../../copperleaf/archive/credit-limits-2025.csv) still carries old limits and 45-day payment terms. The Step 23 [task record](../../step-23-when-it-goes-wrong/failed-run/task-record.md) and [output](../../step-23-when-it-goes-wrong/failed-run/output.md) show those values being used in the failed run.

Use v4.0 to settle any disagreement about the rules. For a customer's current credit limit, §3.2 points to [customers.csv](../../copperleaf/customers.csv).

## Memory in ChatGPT and Claude

- **ChatGPT.** This thread contains the worker's name, the Step 16 task, the ChatGPT platform choice, and the discussion of policy v4.0. That is visible chat context. The contents and settings of saved account or project memory have not been verified.
- **Claude.** The [Role Contract](role-contract.md) documents the Claude pilot and says fresh runs reload approved inputs and continuity records. The contents and settings of Claude's account or project memory have not been verified.
- **What the worker may remember.** Keep low-risk preferences and pointers, such as “Rosa prefers the overdue list sorted by due date” or “recheck the dispute record before drafting a reminder.” Keep bank details and customer contact details out of memory. Look up payment terms, limits, balances, approval status, and case status in their governed records each run.
- **When sources disagree.** Follow the approved KSoR for policy, the case file for where work stands, and company systems for current facts. Record the discrepancy in the case file and flag it to the record owner. For example, if memory recalls 45-day standard terms, apply policy v4.0's 30-day terms and flag the stale recollection to Rosa.
- **Wipe test.** A fresh run without memory should still reach the correct result from the approved sources. Ask again if a formatting preference is missing.

[The AI Agent Factory §4.3, “Memory remembers”](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/memory-remembers/)

## SSoR in the bootcamp today

- **PAY-9037.** [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md) say to leave the payment unallocated until Ben confirms what it pays. The month-end [corrections.csv](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv) records that Ben confirmed by phone on 2 November 2026 that it matches INV-4220.
- **INV-4199.** [invoices.csv](../../copperleaf/invoices.csv) marks it as disputed. The [Brickyard email](../../copperleaf/emails/02-brickyard-dispute.md) describes the damaged delivery and returned goods.
- **Case history.** Chapter 4.4 calls for a governed history per matter that shows where it stands, who recorded each step, what evidence supports it, and what comes next. Corrections are added as new entries so earlier steps remain traceable. These records supply pieces of that history across several files.

[The AI Agent Factory §4.4, SSoR tracks where the work stands](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/ssor-tracks/)

## DSoR in the bootcamp today

- **What is in place.** The Role Contract specifies read-only access to approved inputs and limits worker writes to internal outputs. Rosa or Ben checks every run before use. For reminders, Rosa checks invoice IDs, source rows, due dates, balances, stages and eligibility against the verified ledger, dispute records and policy v4.0. The worker flags missing or conflicting evidence. Authorized staff handle sends, ledger changes, holds and approvals in their own roles.
- **What the run demonstrates.** The Step 15 run checked its staged snapshot for duplicate invoice IDs, recalculated days overdue and excluded the disputed invoice. It paused before release because the run lacked independent ledger confirmation, complete dispute records and approved templates. The run record captures these checks and stop points.
- **What chapter 4.5 adds.** A governed connection checks the worker's identity, delegated authority, applicable rules, required approval, current system state and whether the action already happened. It records the checks, approval and outcome for each action. The repo documents a dedicated worker identity as a target. It shows no live write connector, system-enforced approval queue, live state or duplicate-action check, or system-generated action log. The documented review is manual, and the read-only boundary is stated in the Role Contract.

[The AI Agent Factory §4.5, DSoR acts](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/dsor-acts/)
