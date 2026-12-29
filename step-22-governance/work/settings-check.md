# Claude settings check

**Status: Learner observations recorded.** These are the settings reported for the Claude account and project used for Step 22.

| Setting | Learner’s observation | Copperleaf rule it supports |
| --- | --- | --- |
| Privacy | Help Improve our AI models is Off. | The model-improvement setting controls whether eligible chats can be used for future model training. Record whether the setting is on, off, or managed by the workspace when evaluating the route in [Governance Record — Data](governance-record.md#which-routes-may-be-used). Approval for the data and purpose still needs to be confirmed. |
| Memory | Generate memory from chats is On. Use account memory is not visible in the project. | Account memory and project memory controls can limit reuse across chats. Record both if visible. The [Role Contract — What it works with](role-contract.md#what-it-works-with) keeps bank details out of AI inputs and memory and customer contact details out of memory. |
| Connectors | None connected. | Connector permissions can limit the sources Claude can reach and actions it can take. Record any connected sources and visible read or write permissions. For the weekly run, the [Governance Record — Data](governance-record.md#which-routes-may-be-used) calls for an approved, read-only source or restricted folder containing only permitted data. |
| Sharing | Only I can access the project, and I found no shared chats. | Project access and shared chats determine who can open the project or conversation. Check both against the authorised audience. The [Authority Envelope — action table](authority-envelope.md#how-to-read-the-table) assigns external release to a person and reserves worker outputs for internal review. |

## What still depends on people

Staff remove bank details before any AI input and apply the contact-name rule before sharing data. Rosa checks that the route is approved for the data and purpose. The person using AI-prepared work reviews it and remains responsible. Ben checks and sends routine reminders, and Rosa signs and sends final notices and handles external release under the Authority Envelope. [Copperleaf policy §§5.3, 10.1–10.4 and 11](../../copperleaf/policies/credit-and-collections-policy.md#10-customer-data-and-ai-tools) · [Governance Record — Data](governance-record.md#data)

[Lesson 10.6 — Carry out the policy in your own app](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/both-ai-vendors/)
