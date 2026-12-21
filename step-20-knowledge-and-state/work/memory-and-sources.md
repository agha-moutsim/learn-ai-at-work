# Memory and sources

## Instruction 7 — ChatGPT web memory check

ChatGPT web showed **No saved memories** in **Settings → Personalization → Saved memories**. There were no saved Copperleaf rules to remove or correct, and no memory changes were made. This result applies to the Saved memories list.

### Temporary Chat outside the project

**Question:** What are Copperleaf’s payment terms?

**Answer as displayed** (site citation buttons shown in brackets):

> If you mean **Copperleaf Technologies Inc.**, its published payment terms generally provide:
>
> - **Payment due:** Within 30 days of receiving the invoice.
> - **Late payment interest:** 2% per month (24% annually), or the maximum rate permitted by law, whichever is lower.
> - **Non-payment:** Copperleaf can suspend services if payment remains outstanding 15 days after written notice.
> - **Taxes:** Applicable sales, VAT, GST and similar taxes are payable by the buyer, in addition to the stated fees.
>
> These terms are stated in Copperleaf's May 2024 SaaS End User Licence Agreement. [assets.applytosupply.digitalmarketplace.service.gov.uk]
>
> Other commercial arrangements may differ. Copperleaf's annual report also indicates that its customer payment terms generally range from **30 to 60 days**, depending on the contract. SaaS and support fees are commonly invoiced annually in advance. [Q4 CDN]
>
> Are you referring to Copperleaf Technologies (the enterprise software company), or a different Copperleaf supplier?

The Temporary Chat answered conditionally about Copperleaf Technologies Inc. and asked which company the question referred to. It cited public sources for that company. The approved [Payment terms, v1](ksor/payment-terms.md) concept gives Copperleaf Supply’s standard terms as **30 days from the invoice date**.


## Instruction 7a — Google Drive connector (simulated)

ChatGPT web disabled Google Drive under Project Sources. The official Google Drive plugin page displayed **Upgrade to Plus**. The second project, folder connection, and live payment-terms test were therefore simulated. No Drive files were uploaded or connected.

| Project | Knowledge source | When to use it |
| --- | --- | --- |
| [Copperleaf Receivables Worker](https://chatgpt.com/g/g-p-6b2848c2608c8191ab41768b67501f1f/project) | Five uploaded, approved v1 concepts. | Use uploads for a fixed snapshot. Replace the uploaded copies when the source changes to avoid stale guidance. |
| Copperleaf Receivables Worker (connected), simulated | A dedicated Google Drive folder with the five approved v1 files: payment-terms.md, credit-limits-and-holds.md, reminder-schedule.md, disputes-and-credit-notes.md, and write-off-approval.md. | Use the connector to retrieve current source files as they change. Grant access only to the intended folder where the connector supports that scope. |

In the simulated setup, the second project uses the same instructions as the uploaded project and gets its knowledge from the Drive folder. The test question is “What are Copperleaf’s payment terms?” The expected result is **30 days from the invoice date**, citing [Payment terms, v1](ksor/payment-terms.md), §2.1. This is the expected result from the file. A connected project response, folder access, and refresh behavior could not be verified.
