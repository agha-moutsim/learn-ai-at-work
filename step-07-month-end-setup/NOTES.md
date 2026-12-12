# Step 07 notes

- Time spent: approximately 4 hours, including reading.
- Reading: added.
- GitHub Desktop showed 0 changed files for learn-ai-at-work. A separate Git check found all six month-end files as untracked in the local checkout, under a duplicated step-07-month-end-setup folder. Move month-end into work directly under the outer step-07-month-end-setup folder, then recheck the Changes tab.
- No commit or push was made.

## October report comparison

- Run date: 2026-11-02. Used the same script, standing instructions, policy version 4.0, and four CSVs, including the correction for PAY-9037.
- Compared the repeat run with the saved corrected October report. The report text and every figure matched. Total open was 39,552.94, the 1-30 day band was 12,227.50, the disputed total was 1,084.06, and unallocated payments totaled 5,087.91.

## Claude hosted comparison

- Ran the same script and inputs in Claude's hosted Python environment on the 2026-11-02 reporting date. The command was `python build_report.py 2026-11-02 --copperleaf /home/claude/run/copperleaf` and exited with status 0.
- Every figure and report entry matched the corrected October report. The input paths reflect Claude's hosted filesystem. Total open was 39,552.94 and unallocated payments totaled 5,087.91.
- Saved the actual Claude output to `work/chatgpt-october-report.md` using the requested filename.
- [Claude run](https://claude.ai/chat/31696f5f-28cc-4a7e-b3a6-af5e36af662a)
