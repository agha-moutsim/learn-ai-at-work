\# Step 01 changes

what's goes wrong:  
PAY-9035      The payment is short.    Blue Tea house paid 50.49 against INV-4227, inovoice shows 100.99 billed and 0.00 paid.

PAY-9036      The payment is too high.   station square kiosks paid 401.05 against INV-4242. Invoice shows 281.05 billed and 0.00 paid

PAY-9039      this looks like duplicate payment.     Sunny Side Diner paid **792.45** against **INV-4215** on **October 3** , eference on **October 27**. The invoice shows **792.45** billed and **0.00** paid.  

PAY-9040       the invoice is already marked.    Quarry Lane Café paid **152.91** against **INV-4122**. The invoice shows **152.91** billed, **152.91** paid, and status **Paid**, leaving **0.00** open.  

PAY-9042       the referenced invoice not found.  Little Fern Café paid **212.40** with reference **INV-9999**. No invoice has that number in the invoice file.





\# Step 02 changes



Report date: Monday, 2 November 2026.



The following files were added under \[Step 02 work](../step-02-three-deliverables/work/):



\- \[figures.csv](../step-02-three-deliverables/work/claude/figures.csv) reconciles the opening ledger after applying 34 matched payments. Eight payments marked “needs a person” remain unapplied. It lists 43 open invoices totaling \*\*40,048.40\*\*, with \*\*20,526.44\*\* past due, including \*\*1,084.06\*\* disputed.

\- \[aged-receivables.xlsx](../step-02-three-deliverables/work/claude/aged-receivables.xlsx) adds a filterable invoice list and a formula-driven age-band and customer summary. The grand total is in `Summary!B8`.

\- \[overdue-memo.docx](../step-02-three-deliverables/work/claude/overdue-memo.docx) briefs Amira on the four accounts with an invoice more than 30 days overdue. The approved revisions moved Harbourline’s proposed hold up front, clarified reminder checks and final-notice ownership, stated the scope, and flagged Westgate’s remittance for verification before chasing.

\- \[memo-rounds.md](../step-02-three-deliverables/work/memo-rounds.md) records both reviews and the grade table. Round 1 scored \*\*8/10\*\* and Round 2 scored \*\*9/10\*\*.

\- \[monday-slides.pptx](../step-02-three-deliverables/work/claude/monday-slides.pptx) adds five slides for Amira’s meeting. The figures were reconciled to the CSV, and the source and report date appear on slides 2–5.

\- \[my-checks.md](../step-02-three-deliverables/work/my-checks.md) documents the reconciliation, invoice-age and payment spot checks, workbook formulas, and policy review. It flags the memo’s wording about reminder eligibility and records that Word pagination was not visually verified.



The Copperleaf source files were left unchanged. No commits or pushes were made.

