enrich_contact [tool]
Enrich Contact
Enrich one person from a LinkedIn URL, email, or name plus company domain with work email and optional phone, waiting for final results.
Cost: 0.98 Deepline credits / $0.098 per matched contact with an email (managed by Deepline)
Guidance: Launcher actions wait for completion and return final payloads with job_id; Deepline Native operations are routed through operation-specific managed key lanes for core, search contact, company enrichment, contact/phone enrichment, and job change.

Inputs:
{
  "custom_fields"?: Record<string, string | number | boolean>,  // Opaque metadata echoed back in finder responses via custom_fields (max 16 keys).
  "domain"?: string,  // "example.com" - Primary domain to match contact to company context (2-500 chars).
  "email"?: string,  // "ada@example.com" - Either professional or personal email to enrich (max 254 chars).
  "first_name"?: string,  // "Ada" - First name for contact match and enrichment resolution (max 100 chars).
  "full_name"?: string,  // "Ada Lovelace" - Full name of the contact if first/last are unavailable (max 250 chars).
  "include_phones"?: boolean,  // If true, enrich phone in the same workflow where possible.
  "last_name"?: string,  // "Lovelace" - Last name for contact match and enrichment resolution (max 100 chars).
  "linkedin"?: string,  // LinkedIn profile id or profile URL slug (max 500 chars).
  "webhook_url"?: string,  // Webhook endpoint for callback delivery (max 2083 chars).
}

Outputs:
{
  "results": object[],
  "company": string,  // company.name.value
  "email": string,  // person.email.value
  "full_name": string,  // person.name.full.value
  "linkedin": string,
  "phone": string,
  "title": string,  // person.job.title.value
}

Run from the CLI:
  deepline run enrich_contact --input '{"custom_fields":{"key":"..."}}'

Run in a play:
  import deepline from 'deepline';
  export default async function () {
    const result = await deepline.tools.execute({
      staleAfterSeconds: 0,
      id: 'enrich_contact',
      tool: 'enrich_contact',
      input: {"custom_fields":{"key":"..."}},
      description: "Enrich Contact",
    });
    const results = result.fields.results.values;
    return { results };
  }

For more detail or examples, see deepline describe --help.
