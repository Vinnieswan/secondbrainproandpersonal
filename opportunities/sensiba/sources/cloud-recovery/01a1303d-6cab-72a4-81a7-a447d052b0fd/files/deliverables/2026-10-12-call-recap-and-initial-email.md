Igor’s main interest was **using Reducto as the document-processing backend for Sensiba’s internal platform**, allowing his team to focus on its core product. I reviewed your Friday, October 9 transcript and [call notes](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a121e884b56597b).

The key points:

- **Their platform:** An internal AI-powered engagement platform for audits, GRC, work papers, and analytics, already partly in production.
- **The challenge:** Processing varied documents efficiently. Igor suspects their current approach may consume unnecessary LLM tokens; the product team needs to confirm the implementation.
- **Relevant documents:** Tax returns, financial statements, valuations, evidence documents, and screenshots.
- **His specific request:** “Don’t send me a presentation, but send me an overview.” He wanted **architecture, API information, and value** to share with James, Sensiba’s product lead/CPO in Australia.
- **Pricing:** You discussed $0.01/page for parsing and $0.02/page for extraction, clarifying that extraction was **not additive**. Igor estimated 100,000+ pages/month and used 500,000 as a working example—approximately $10,000/month for extraction before volume discounts.
- **Next step:** Igor will gauge James’s interest. James owns the platform’s integration and build decisions; no pilot or rollout date was agreed.

Here’s a draft you can send:

---

**To:** izaika@sensiba.com  
**Subject:** Sensiba + Reducto — architecture, APIs, and value for your platform

Hi Igor,

Thanks for the conversation on Friday. As requested, here’s a brief overview you can share with James.

The opportunity we discussed is to use Reducto as the document-processing backend within Sensiba’s engagement platform, so your team can focus on audit workflows, GRC, and analytics while we handle document parsing and extraction.

**How it would fit:**  
Sensiba’s document intake → Reducto’s parsing/extraction APIs → structured JSON returned to your platform → your existing analytics and audit workflows.

Our Parse API converts documents into structured content while preserving tables, layout, and context. Our Extract API pulls the fields your team needs using defined schemas and returns structured JSON with confidence scores. This is relevant to the tax returns, financial statements, valuations, evidence documents, and screenshots you mentioned.

For Sensiba, the potential value is reducing the engineering effort required to maintain document-processing pipelines, improving the inputs to your downstream AI workflows, and reducing the need to have general-purpose models handle the full document-processing workload. We can assess those benefits against your current approach using representative documents.

On pricing, we discussed $0.01/page for parsing or $0.02/page for extraction; the extraction rate is not an additional charge on top of parsing. At the illustrative 500,000 pages/month, extraction would be approximately $10,000/month before volume discounts. We can refine that once we understand the actual volume and processing requirements.

Once you’ve connected with James, would it make sense to arrange a technical session with him and the product team? We can walk through the integration architecture, review sample inputs and outputs, and identify a focused workflow to evaluate.

Best,  
Vinnie
