import deepline from 'deepline';
/** @mermaid
flowchart TD
  A[Five unresolved contacts] --> B[Find work email with Datagma]
  B --> C[Verify Conduent addresses with Kitt]
  C --> D[Return validated emails or explicit misses]
  class B,C,D sketch
*/
export default async function(input: {contacts: {name: string; first_name: string; last_name: string; domain: string; company_name: string; linkedin_url?: string}[]}) {
  // @mermaid-node A type:"dataset" out:"rows"
  const rows = await deepline.dataset('contacts', input.contacts)
    .withColumn('lookup', async row => {
      const slug = row.linkedin_url?.split('/in/')[1]?.split('/')[0];
      const result = await deepline.tools.execute({
        id: 'find_email', tool: 'datagma_find_email', staleAfterSeconds: 2592000,
        input: {fullName: row.name, companyDomain: row.domain, companyName: row.company_name, ...(slug ? {linkedInSlug: slug} : {})},
        description: 'Find work email for an unresolved approved contact.'
      });
      return {email: result.fields.email.value ?? null, status: result.fields.email_status.value ?? null, receipt: result._metadata?.execution?.receiptKey ?? null};
    })
    .withColumn('candidate_email', row => row.lookup.email?.toLowerCase().endsWith('@conduent.com') ? row.lookup.email : null)
    .withColumn('verification', async row => {
      if (!row.candidate_email) return null;
      const result = await deepline.tools.execute({
        id: 'verify_email', tool: 'trykitt_verify_email', staleAfterSeconds: 2592000,
        input: {email: row.candidate_email, realtime: true},
        description: 'Verify the returned company-domain email before CRM use.'
      });
      return {email: result.fields.email.value ?? null, status: result.fields.email_status.value ?? null, receipt: result._metadata?.execution?.receiptKey ?? null};
    })
    .withColumn('email', row => row.verification?.status?.verified === true && row.verification?.status?.status === 'valid' ? row.candidate_email : null)
    .withColumn('email_validated', row => Boolean(row.email))
    .withColumn('miss_reason', row => row.email ? null : row.candidate_email ? 'verification_not_valid' : 'no_company_domain_email')
    .run({key: 'name'});
  return {rows};
}
