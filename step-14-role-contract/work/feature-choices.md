# Copperleaf Receivables Worker feature choices

[The AI Agent Factory, §2.4](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/) guides these choices. The pilot uses one project for standing rules and approved reference files. Each run reads fresh, approved exports and continuity records staged in its task files. If those records later live in another app, use an approved connector with read-only source access. Customer correspondence is supplied as evidence with bank details removed.

| Responsibility | Needs | Can skip | Why |
|---|---|---|---|
| Monday receipts | Project, skill, code execution, scheduled task | Research, connector, separate schedule for individual remittances | Reuse the matching procedure each Monday, use code to reconcile references and amounts, and have staff submit individual remittances as cases arise. |
| Weekly collections | Project, skill, code execution, scheduled task | Research, connector | Each Monday, calculate aging and balances from the staged ledger, then use the same statement and reminder procedure against the current policy. |
| Reporting | Project, skill, code execution, scheduled task for month-end | Research, connector, schedule for renewal briefs | Run the saved reporting procedure on the first working morning, use code for repeatable totals, and prepare each bank brief on request from checked figures. |
| Credit reviews | Project, skill, code execution, scheduled task for February | Research, connector, separate schedule for case reviews | Apply the same review rules to official limits and payment history, calculate exposure and hold thresholds, and let staff start reviews triggered by late payments or other case evidence. |
| Disputes and adjustments | Project, skill | Research, code execution, connector, scheduled task | Staff submit cases as they arise and the worker follows the same evidence checklist using approved records and checked amounts. |
| Policy quick reference | Project, skill | Research, code execution, connector, scheduled task | When staff supply a newly approved policy, use the same section-by-section summary and verification checklist. |
