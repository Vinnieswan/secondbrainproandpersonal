# 2026-11-16-ryan-eval-overview

Source: Codex chat 6afb2db6-fb20-8191-acdc-3d726ccf60d3. Unsent draft preserved 2026-11-16. Historical call claims do not supersede newer account evidence.

Ryan — context from the last call Joseph and I had with Tom Kelshaw at WPP:

**The eval needs to prove first-pass accuracy across diverse invoice formats and languages.** Tom is comparing us against Azure Content Understanding in Foundry. Accuracy is the first gate; commercials follow once he’s confident in the results. Latency is secondary.

WPP’s current setup requires substantial training and human correction, especially when entering new markets. They’re rebuilding their document-processing platform ahead of adding 10+ markets next year, so Tom wants a provider that performs well immediately and reduces ongoing maintenance.

For the eval:

- **Dataset:** Tom committed to getting Matt’s team to send ~2,500 representative invoices plus corresponding data/CSV manifest, covering France, Spain, Bahasa, and other target markets. WPP has five years of human-corrected data to benchmark against.
- **Schemas:** Required fields vary by market and use case—IBAN, PO, buy ID, work order, tax fields, etc. Joseph already demoed pipelines built from the initial samples.
- **Expected output:** Report first-pass accuracy, identify the misses, and explain what configuration or schema changes would close the gaps toward 100%.
- **Key concern:** Tom wants to avoid repeatedly correcting outputs and triggering retraining. We need to make the improvement process clear, including any ongoing work required from WPP.
- **Benchmark nuance:** Some human corrections reflect information outside the invoice—for example, an email overriding the printed PO. We should distinguish those from extraction errors.

Tom estimated 10–15M PDF invoices annually across the top markets, pending confirmation. He was targeting completion before November 26 and sounded motivated to sign if accuracy checks out.

For eval design, I’d suggest separating the schema-tuning sample from the scored set and showing results by market and field, alongside the overall score, so Tom can assess how reliably this will automate processing.
