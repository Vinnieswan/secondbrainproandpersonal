# revantage evaluation

Provider: Attio
Email ID: `b17263a6-e8db-4f9a-b0a0-21fb1fa8771c`
Mailbox ID: `52bf227e-f23a-4169-9f5b-a5ef38a23eb5`
Sent: 2026-09-10T13:41:15.000Z
From: vinnie@reducto.ai
To: ewiener@revantage.com, ksingh@revantage.com, james@reducto.ai, kimani.mbugua@revantage.eu, tvigilante@revantage.com
Retrieved: 2026-10-28T15:16:15.799Z
Coverage: complete body returned by Attio; original RFC822 headers and attachment bytes unavailable.

## Original email body

Hi Edward and Kimani

Your build-versus-buy framing stuck with me. The larger opportunity isn’t simply
improving one utility-bill pipeline.

Revantage is deciding whether to continue assembling and maintaining
document-extraction infrastructure—or establish a reusable, governed layer that
could support new use cases across roughly 60 portfolio companies.

Engineering teams choose Reducto because it provides zero-shot document
understanding across varying layouts. They don’t need to train a new model or
create and maintain templates every time a bill format, language, or document
type changes. That removes significant engineering and maintenance work as use
cases expand.

If Reducto can eliminate the second validation pass, improve completeness on
long and multilingual documents, and reduce the engineering required for each
new workflow, your team can focus on portfolio-specific applications and
integrations rather than rebuilding extraction infrastructure.

A few answers I could have made crisper:

 * Integration: Reducto is API-first. Parse and Extract can be called
   independently, return structured JSON, and feed directly into Databricks,
   Genie spaces, or other downstream systems. Reducto can strengthen your
   existing model stack rather than requiring you to replace it.
 * Deployment and residency: We support SaaS, hybrid VPC on Azure, and fully
   self-hosted deployment. With hybrid VPC, documents remain in your Azure
   environment while Reducto performs inference. We also support immediate
   post-processing deletion; we can map the exact configuration to your UK/EU
   requirements.
 * Economics: List pricing is one cent per page for Parse and two cents for
   Extract, with batch and volume efficiencies available. The fairest comparison
   should include your complete current cost: GPT processing, the second judge
   pass, and the engineering required to build, monitor, and maintain the
   workflow.

Two relevant evaluations:

 * GDP.pdf evaluation
   [https://reducto.ai/blog/reducto-raises-frontier-model-accuracy]: adding
   Reducto’s structured parse improved fully correct tasks by nine percentage
   points while reducing reasoning-token usage by 13%.
 * LongExtractionBench [https://www.micro1.ai/benchmark/long-extraction]: across
   225 difficult documents averaging 358 pages, Reducto Deep Extract completed
   all 225 and achieved 99.6% precision and recall.

Rather than asking you to rely on benchmarks, I suggest we prove this against
Revantage’s environment:

 1. Test 20–30 of your hardest utility bills, including long and multilingual
    examples.
 2. Compare Reducto with your current workflow on completeness, field accuracy,
    total cost, and the need for a second pass.
 3. Agree on the success threshold before testing.
 4. If we meet it, scope an initial portfolio-company pilot and a repeatable
    model for additional use cases.

Attached is our NDA.  Please let me know if you will need us to sign yours. I am
going to assume that we can get an NDA signed by early next week. With that in
mind, can we reconnect sometime late next week? Perhaps Thursday? 

Best,
Vinnie

