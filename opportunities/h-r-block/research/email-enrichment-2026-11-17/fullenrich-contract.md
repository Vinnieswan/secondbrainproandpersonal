fullenrich_bulk_enrich [tool]
Bulk Enrich
Find work emails, personal emails, and mobile phone numbers for up to 50 contacts at once from name plus company or LinkedIn URL, using asynchronous waterfall enrichment.
Cost: Variable Deepline pricing based on matched email and phone data; the final charge is shown after usage reconciliation. (managed by Deepline) — observed 3.454 avg, 164.5 max credits/call (5900 observed, last 60 days)
Guidance: Submit enrichment and reverse-email jobs asynchronously, then poll the matching get-result endpoint. Use people/company search for synchronous prospecting.
Features (deepline describe fullenrich_bulk_enrich --feature <name>[=<value>]):
  byok  Run it on your own provider credentials.

Inputs:
{
  "data": {
    "company_name"?: string,
    "custom"?: Record<string, string>,
    "domain"?: string,  // "example.com"
    "enrich_fields"?: ("contact.emails" | "contact.phones" | "contact.personal_emails")[],
    "first_name"?: string,  // "Ada"
    "last_name"?: string,  // "Lovelace"
    "linkedin_url"?: string,  // "https://www.linkedin.com/in/ada-lovelace"
  }[],
  "max_wait_ms"?: integer,  // 30000 - Maximum time to wait for a terminal FullEnrich result. Defaults to 30000 ms; larger values are clamped to the Deepline async sync-wait ceiling.
  "name": string,  // Readable enrichment batch name shown in the FullEnrich dashboard.
  "poll_interval_ms"?: integer,  // 2000 - Polling interval used while wait_for_completion is true. Defaults to 2000 ms.
  "wait_for_completion"?: boolean,  // true - When true or omitted, wait for the FullEnrich batch to finish and return terminal rows. Set false to return only the async launcher response.
  "webhook_url"?: string,  // Optional webhook URL triggered by FullEnrich when the batch finishes.
}

Outputs:
{
  "data": object[],
  "phone": string,
}

Other response fields (enrichment_id) are in result.toolResponse.rawV2. --full-schema lists them.

Run from the CLI:
  deepline run fullenrich_bulk_enrich --input '{"data":[],"name":"..."}'

Run in a play:
  import deepline from 'deepline';
  export default async function () {
    const result = await deepline.tools.execute({
      staleAfterSeconds: 0,
      id: 'fullenrich_bulk_enrich',
      tool: 'fullenrich_bulk_enrich',
      input: {"data":[],"name":"..."},
      description: "Bulk Enrich",
    });
    const data = result.fields.data.values;
    return { data };
  }

For more detail or examples, see deepline describe --help.
