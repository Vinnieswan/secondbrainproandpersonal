prebuilt/person-to-email-batch [prebuilt play]
Work Email CSV from Names and Domains or LinkedIn
Find work emails for a CSV from names and company domains or LinkedIn profiles. The main domain drives lookups. The waterfall prefers an eligible address on the supplied domain. Set strict_domain to auto to stop at the first eligible address.
Cost: 0.179 avg, 0.194 median, 0.833 max Deepline credits per row (88 observed runs; not a quote)

Inputs:
{
  "csv": CsvInput<{  // Runtime CSV input path supplied through deepline run --input, for example {"csv":"leads.csv"}. - Headers match these names ignoring case, spaces and punctuation ("LinkedIn URL" reads as linked_in_url); map any other header in columns.
    "linkedin_url"?: string,  // person.linkedin.url.value - "https://www.linkedin.com/in/ada-lovelace" - CSV header: LINKEDIN_URL
    "first_name"?: string,  // person.name.first.value - "Ada" - CSV header: FIRST_NAME
    "last_name"?: string,  // person.name.last.value - "Lovelace" - CSV header: LAST_NAME
    "domain"?: string,  // company.domain.value - "example.com" - CSV header: COMPANY_DOMAIN
    "company_name"?: string,  // company.name.value - CSV header: COMPANY_NAME
    "alternate_domains"?: string,  // Domains for this row, separated by commas, semicolons, pipes, whitespace, or bullets. JSON arrays also work. A blank inherits the batch option. Use [] to allow only the main domain. - CSV header: ALTERNATE_DOMAINS
  }>,
  "columns"?: {  // Optional CSV header aliases keyed by canonical play input field. - Your CSV header for a column, e.g. {"linkedin_url": "My Header"}. CLI: --columns.linkedin_url "My Header"
    "linkedin_url"?: string | string[],
    "first_name"?: string | string[],
    "last_name"?: string | string[],
    "domain"?: string | string[],
    "company_name"?: string | string[],
    "alternate_domains"?: string | string[],
  },
  "linkedin_lookup"?: boolean,  // false - If no profile URL was supplied, search after a name-and-domain miss or when prefer mode is still looking for a supplied-domain email.
  "strict_domain"?: "any" | "auto" | "prefer" | "strict" | true | false,  // "prefer" - Use any to accept finder results from any domain, auto to accept the first eligible domain, prefer to keep looking for an eligible email on the supplied domain, or strict to require the supplied domain. Legacy true means strict and false means any. An explicit alternate_domains list limits eligible alternates in any, auto, and prefer.
  "alternate_domains"?: string[],  // Exact additional email domains to allow. An empty list allows only the main domain. Applies to every row unless its ALTERNATE_DOMAINS column supplies a list. With no list, strict_domain controls which domains can be returned.
  "confirm_catch_all"?: boolean,  // true - Check catch-all emails on the name-and-domain route with BounceBan by default (about 0.1 credits per check). Confirmation sets email_validation_status to "valid" and email_validated to true. Rejection drops the address and lets the waterfall try other finders. Set false to skip the extra check. Skipped or inconclusive checks leave the address as "catch_all" with email_validated false. BounceBan can confirm wrong addresses and reject real ones.
  "validation"?: "none" | "kitt" | "zerobounce",  // "kitt" - Choose kitt (default), zerobounce, or none. None skips separate mailbox verification, catch-all confirmation, and the provider domain agreement fallback. Finders can still report their own validation.
  "provider_domain_agreement"?: boolean,  // false - In auto or prefer mode, use two distinct finders reporting the same alternate domain as evidence on a miss. The candidate must match the contact name, receive mail, and pass mailbox verification. An explicit alternate_domains list takes precedence.
  "staleAfterSeconds"?: integer,  // 2592000 - Reuse matching finder, verifier, and search results for this many seconds. Set 0 for fresh provider calls.
}

Outputs:
{
  "rows": PlayDataset<{  // Durable row dataset. Each row preserves the original CSV columns and adds the email columns.
    ...csv,
    "email": string | null,  // person.email.work.value - Resolved email address, or null if none was found. Typical coverage on a B2B list: a validated work email for about 75% of contacts. A catch_all address (email_validated false) counts as unverified.
    "email_source": string | null,  // person.email.work.source.value - Waterfall step that produced the resolved email.
    "email_route": string | null,  // Which leg found the email: name_and_domain or linkedin.
    "email_validation_status": string | null,
    "email_validated": boolean,  // person.email.work.validated.value - True when the final email passed validation before being returned.
    "miss_reason": string | null,  // Why no email was returned: missing_identifiers or no_valid_work_email.
  }>,
}

Run from the CLI:
  deepline run prebuilt/person-to-email-batch --input '{"csv":"..."}'

Run in a play:
  import deepline from 'deepline';
  export default async function () {
    const output = await deepline.runPlay('person_to_email_batch', 'prebuilt/person-to-email-batch', {"csv":"..."});
    const rows = output.rows;
    return { rows };
  }

Source: deepline plays get prebuilt/person-to-email-batch --source --out ./person-to-email-batch.play.ts

For more detail or examples, see deepline describe --help.

Play page: https://code.deepline.com/dashboard/plays/prebuilt%2Fperson-to-email-batch
