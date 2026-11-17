prebuilt/person-to-email [prebuilt play]
Work Email from Name and Domain or LinkedIn
Find a work email from name and company domain or a LinkedIn profile. The main domain drives lookups. The waterfall prefers an eligible address on the supplied domain. Set strict_domain to auto to stop at the first eligible address.
Cost: 0.311 avg, 0.13 median, 1.53 max Deepline credits per run (13 observed runs; not a quote)

Inputs:
{
  "linkedin_url"?: string,  // person.linkedin.url.value - "https://www.linkedin.com/in/ada-lovelace" - LinkedIn profile URL used when the name-and-domain route misses or cannot run.
  "first_name"?: string,  // person.name.first.value - "Ada" - Contact first name.
  "last_name"?: string,  // person.name.last.value - "Lovelace" - Contact last name.
  "domain"?: string,  // company.domain.value - "example.com" - Main company website domain used for lookups. Required with strict_domain or alternate_domains.
  "company_name"?: string,  // company.name.value - Optional company name for provider context.
  "linkedin_lookup"?: boolean,  // false - If no profile URL was supplied, search after a name-and-domain miss or when prefer mode is still looking for a supplied-domain email.
  "strict_domain"?: "any" | "auto" | "prefer" | "strict" | true | false,  // "prefer" - Use any to accept finder results from any domain, auto to accept the first eligible domain, prefer to keep looking for an eligible email on the supplied domain, or strict to require the supplied domain. Legacy true means strict and false means any. An explicit alternate_domains list limits eligible alternates in any, auto, and prefer.
  "alternate_domains"?: string[],  // Exact additional email domains to allow. An empty list allows only the main domain. With no list, strict_domain controls which domains can be returned.
  "confirm_catch_all"?: boolean,  // true - Check catch-all emails on the name-and-domain route with BounceBan by default (about 0.1 credits per check). Confirmation sets email_validation_status to "valid" and email_validated to true. Rejection drops the address and lets the waterfall try other finders. Set false to skip the extra check. Skipped or inconclusive checks leave the address as "catch_all" with email_validated false. BounceBan can confirm wrong addresses and reject real ones.
  "validation"?: "none" | "kitt" | "zerobounce",  // "kitt" - Choose kitt (default), zerobounce, or none. None skips separate mailbox verification, catch-all confirmation, and the provider domain agreement fallback. Finders can still report their own validation.
  "provider_domain_agreement"?: boolean,  // false - In auto or prefer mode, use two distinct finders reporting the same alternate domain as evidence on a miss. The candidate must match the contact name, receive mail, and pass mailbox verification. An explicit alternate_domains list takes precedence.
  "staleAfterSeconds"?: integer,  // 2592000 - Reuse matching finder, verifier, and search results for this many seconds. Set 0 for fresh provider calls.
}

Outputs:
{
  "email": string | null,  // person.email.work.value - Resolved email address, or null if none was found. Typical coverage on a B2B list: a validated work email for about 75% of contacts. A catch_all address (email_validated false) counts as unverified.
  "email_source"?: string | null,  // person.email.work.source.value
  "email_route": string | null,
  "email_validated": boolean,  // person.email.work.validated.value
  "email_validation_status"?: string | null,
  "miss_reason": string | null,
}

1 secondary field hidden: waterfall_attempts. --verbose shows it.

Run from the CLI:
  deepline run prebuilt/person-to-email --input '{"linkedin_url":"https://www.linkedin.com/in/ada-lovelace"}'

Run in a play:
  import deepline from 'deepline';
  export default async function () {
    const output = await deepline.runPlay('person_to_email', 'prebuilt/person-to-email', {"linkedin_url":"https://www.linkedin.com/in/ada-lovelace"});
    const email = output.email;
    return { email };
  }

Source: deepline plays get prebuilt/person-to-email --source --out ./person-to-email.play.ts

For more detail or examples, see deepline describe --help.

Play page: https://code.deepline.com/dashboard/plays/prebuilt%2Fperson-to-email
