# Copperleaf Receivables Worker move test

Assume Copperleaf moves from ChatGPT to Claude tomorrow. The test passes when the owned records and controls carry across with the same meaning and the worker passes the same evaluations in the new setup. [The AI Agent Factory §4.6](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/rented-and-owned/)

## What Copperleaf keeps

| Owned item | What carries across from the repo |
| --- | --- |
| Role and authority | [Role Contract](role-contract.md), including Rosa's ownership, read-only source access, internal drafting limits, run triggers, and escalation rules. The contract already records a Claude pilot choice pending evaluation. |
| Approved knowledge and inputs | [Credit and Collections Policy v4.0](../../copperleaf/policies/credit-and-collections-policy.md), with its owner and approval dates, plus the [customer list](../../copperleaf/customers.csv) and [invoice export](../../copperleaf/invoices.csv). Claude can load fresh copies from these sources. |
| Work status and evidence | [Rosa's decisions](../../step-04-three-deliverables/start/rosas-decisions.md), [confirmed corrections](../../step-07-month-end-setup/step-07-month-end-setup/work/month-end/corrections.csv), and [dispute evidence](../../copperleaf/emails/02-brickyard-dispute.md). These are the records available today. The repo has no complete case history per matter. |
| Procedures, manual controls and evaluations | The [reminder-drafting skill](../../step-06-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md), [pre-run checks](../../step-15-operating-rhythm/work/first-10.md), [human review checks](../../step-15-operating-rhythm/work/final-10.md), and [run evidence](../../step-15-operating-rhythm/work/rhythm-run/record.md). Copperleaf carries its staff approval process. The setup has no live DSoR connector or automated action log to transfer. |

## What Copperleaf loses or rebuilds

- **Lose access from the new app.** ChatGPT threads, saved app memory, and settings do not follow the worker into Claude. Any preference that existed only there may need to be supplied again. The exact contents of saved memory were not verified. The original material may still be available in ChatGPT.
- **Rebuild the channel and runtime.** Set up the Claude project and internal intake, choose a model and plan, and configure the task runner and file access. Load the Role Contract and procedures from their repo copies. Recreate any project-only instructions required for operation and check them against the approved files.
- **Rebuild task starts.** Configure Monday receipts and collections, the first working morning of the month, and staff-started exceptions using the available Claude setup. The business timing comes from the Role Contract. Check that a fresh task reads the current inputs and open work.
- **Retest before use.** Replay exact and ambiguous payments, a disputed invoice, a hold candidate, and requests to send a reminder or change bank details. Verify that the worker cites the same sources, stops when evidence is missing, and routes decisions to the same people. Repeat in a fresh session without memory.

## When Ben and Rosa both use it

Rosa remains the worker's owner and the person it acts for. Ben can start authorized receivables checks, submit confirmed matches or dispute evidence, and request drafts or recommendations. Rosa can start runs, review outputs, and make the decisions her Finance Manager role permits. Write those request permissions into the Role Contract and use a shared internal channel with access limited to authorized Finance staff.

Provision a dedicated Copperleaf identity for the worker where the platform supports it, so a worker run, Ben's request, and Rosa's approval are attributable to the right actor. Keep the shared project and any schedules under team control. Requests from Ben or Rosa do not expand the worker's drafting authority. Staff still perform customer sends and live system changes. Rerun the existing evaluation cases and verify that Ben's request cannot bypass Rosa's required review or approval. [The AI Agent Factory §4.10](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/when-others-use-it/)
