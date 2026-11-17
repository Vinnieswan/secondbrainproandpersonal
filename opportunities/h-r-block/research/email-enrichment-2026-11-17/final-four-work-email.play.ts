import deepline from 'deepline';

/** @mermaid
flowchart TD
  lookup[Find company matched work emails] --> results[Retain identity and source evidence]
*/
export const config = {
  name: 'hrblock-final-four-work-email-20261117',
  description: 'Find work emails for four explicitly approved H&R Block contacts; no phone lookup or outreach.',
};

export default async function (input: {
  contacts: Array<{ source_id: string; nooks_id: string; name: string; first_name: string; last_name: string; linkedin_url: string }>;
}) {
  // @mermaid-node lookup type:"dataset" out:"rows"
  const rows = await deepline.dataset('work_email_checks', input.contacts)
    .withColumn('enrichment', async (row) => {
      return await deepline.tools.execute({
        id: 'company_work_email',
        tool: 'enrich_contact',
        input: {
          full_name: row.name,
          first_name: row.first_name,
          last_name: row.last_name,
          domain: 'hrblock.com',
          linkedin: row.linkedin_url,
          include_phones: false,
          custom_fields: { source_id: row.source_id, nooks_id: row.nooks_id },
        },
        staleAfterSeconds: 0,
        description: 'Find the current H&R Block work email for the supplied identity.',
      });
    })
    .withColumn('provider_response', (row) => row.enrichment.response)
    .withColumn('emails', (row) => {
      const raw: any = row.provider_response;
      const email = raw?.output?.email ?? raw?.output?.person?.professional_email ?? null;
      return typeof email === 'string' ? [email] : [];
    })
    .run({ key: 'source_id', undrawnColumns: ['enrichment', 'emails', 'provider_response'] });
  // @mermaid-node results
  return { rows };
}
