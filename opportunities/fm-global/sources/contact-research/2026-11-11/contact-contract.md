prebuilt/company-to-contact [prebuilt play]
Role Contact at Company
Find people at a company by role, from its domain, name or LinkedIn company URL plus the roles you want and an optional seniority. Returns the role-matched contacts, or a miss reason when none qualify.
Cost: 0.344 avg, 0.08 median, 1.52 max Deepline credits per run (100 observed runs; not a quote)
Guidance: Calling company_titles first is strongly recommended. Select relevant roster titles and pass them in roles to search titles the target company actually uses. Verify returned titles and current employment.

Inputs:
{
  "company_name"?: string,  // company.name.value
  "domain"?: string,  // company.domain.value - "example.com"
  "linkedin_company_url"?: string,  // company.linkedin.url.value
  "roles": string[],  // Titles to find, separated by ; , or |. A person matches when every word of one role is in their title, in any order: "VP Engineering" matches "VP of Engineering" and "CTO" matches "Chief Technology Officer". Default: VP Sales; Head of Sales; VP Marketing.
  "seniority"?: unknown[],  // Seniority levels, separated by ; , or |: C-Level, Founder, VP, Head, Director, Manager, Senior, Entry or Intern. Default: VP; Head; Director; C-Level.
  "limit"?: number,  // Role-matched contacts wanted per company, 1-10 (default 3). Sources are searched cheapest first. The search stops once this many people match, or once a source returns fewer people than asked for and at least one of them matches. Every person a source returns is billed.
}

Outputs:
{
  "contacts": {
    "first_name"?: string | null,  // person.name.first.value
    "last_name"?: string | null,  // person.name.last.value
    "title"?: string | null,  // person.job.title.value
    "email"?: string | null,  // person.email.value
    "linkedin_url"?: string | null,  // person.linkedin.url.value
    "location"?: string | null,  // Where the person is based, as the source reports it.
    "source"?: string | null,
    "role_match_status"?: string | null,  // matched for every contact. In rejected_candidates, provider_candidate means a source returned the person for these roles but the title does not match one.
    "role_match_evidence"?: string[],
    "company_match_evidence"?: string[],
    "identity_evidence"?: string[],
    "confidence"?: string | null,
    "needs_review"?: boolean,
    "miss_reason"?: string | null,
  }[] | null,
  "contact_found": boolean,
  "miss_reason": string | null,
}

3 secondary fields hidden: source_attempts, rejected_candidates, company_to_contact_by_role_waterfall. --verbose shows them.

Run from the CLI:
  deepline run prebuilt/company-to-contact --input '{"roles":[]}'

Run in a play:
  import deepline from 'deepline';
  export default async function () {
    const output = await deepline.runPlay('company_to_contact', 'prebuilt/company-to-contact', {"roles":[]});
    const contacts = output.contacts;
    return { contacts };
  }

Source: deepline plays get prebuilt/company-to-contact --source --out ./company-to-contact.play.ts

For more detail or examples, see deepline describe --help.

Play page: https://code.deepline.com/dashboard/plays/prebuilt%2Fcompany-to-contact
