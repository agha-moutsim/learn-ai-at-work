# Step 21 notes

Status: notes and final review complete for the core path.

Route: Core path
Hours: in class (independent build sessions) about 4 · at home (reading and quiz) about 1 · total 5

I followed the core path and worked on my own. I spent about 4 hours on the hands-on work and 1 hour on reading and the quiz, for 5 hours total.

## How I started the payment check

I created payments-2026-11-03.csv in work/inbox and asked ChatGPT to run the unmatched-payment check manually as a simulation.

## Prompts I wrote

- Map the weekly receivables workflow against lesson 9.1, the collections policy and my Authority Envelope.
- Create both job sheets, the case file and the review contracts.
- Run and check the simulated November 2 report, and run the simulated November 3 payment check.
- Write the team handoff, build Amira’s plan in stages, and update the role contract to Draft 8.

I’d rewrite the Monday report prompt. I’d say upfront to run it manually in ChatGPT as a simulation, use November 2, 2026, and give the exact folder for the report and checker files.

## Check yourself (on my own, without AI)

Chapter 9 overall score: **8/10 (80%)**. The results screen displayed one exam-domain score.

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | Unavailable | — |
| 2. Output evaluation and quality control | Unavailable | — |
| 3. Capability, model and context selection | Unavailable | — |
| 4. Workflow design and integration | 4/4 (100%) | — |
| 5. Configuration and knowledge management | Unavailable | — |
| 6. Responsible use, data protection and governance | Unavailable | — |

The quiz pointed to [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/) and [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/) for the missed questions.

## Step 21 practice questions

**Repo practice set: 12/14 (86%).** This is the separate 14-question practice set.

| Exam domain | Correct |
| --- | ---: |
| 3. Capability, model and context selection | 2/2 |
| 4. Workflow design and integration | 7/9 |
| 5. Configuration and knowledge management | 1/1 |
| 6. Responsible use, data protection and governance | 2/2 |

- Question 6: chose B. The correct answer was C. Check that the input is present and current before proceeding. [Lesson 9.2](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)
- Question 11: chose C. The correct answer was B. Tell the team when the job runs, what it does, where its authority ends, and who reviews it. [Lesson 9.4](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

## Reflection

- What I learned: I learned to define the trigger, inputs, and limits before running a recurring AI job, and name who checks the result, by when, and what they do if it’s missing.
- What was hard, and how I got past it: The hardest part was finding the Monday report after the cloud run didn’t push a branch. I got past it by running the report manually in ChatGPT as a simulation and checking the totals against my corrected Step 9 report.
- What I will learn next on my own: I’ll reread lessons 9.1 and 9.3, then try designing another recurring job with clear limits and a named reviewer who knows what to do if the result is missing.
