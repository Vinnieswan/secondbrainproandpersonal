trykitt_verify_email [tool]
Verify Email
Verify one email address. Creates a paid verification and waits for the result, including unknown/catch-all outcomes.
Cost: 0.03 Deepline credits / $0.003 per result (managed by Deepline)
Guidance: Find a business email using fullName and domain, or verify one email. Calls wait for a synchronous result. Found emails are already verified; no-result searches are free.
Rate limit: 4 requests/second
Features (deepline describe trykitt_verify_email --feature <name>[=<value>]):
  byok  Run it on your own provider credentials.

Inputs:
{
  "email": string,  // "ada@example.com"
  "realtime"?: boolean,  // true - Synchronous results only. Must be true when supplied.
  "treatAliasesAsValid"?: boolean,
}

Outputs:
{
  "email": string | null,  // person.email.value
  "email_status": EmailStatus,  // person.email.status.value
}

Types:
  EmailStatus = {
    "verdict": "send" | "send_with_caution" | "verify_next" | "hold" | "drop",
    "status": "valid" | "invalid" | "catch_all" | "valid_catch_all" | "unknown" | "do_not_mail" | "spamtrap" | "abuse" | "disposable",
    "verified": boolean,
    "confidence": number | null,
    "reasons": string[],
    "signals": {
      "catch_all": boolean | null,
      "deliverability": "high" | "medium" | "low" | "unknown",
      "mx_class": "consumer_mailbox" | "workspace_mailbox" | "security_gateway" | "on_prem" | "unknown",
      "mx_provider": string | null,
      "mx_record": string | null,
      "fraud_score": number | null,
      "disposable": boolean | null,
      "role_based": boolean | null,
      "free_email": boolean | null,
      "abuse": boolean | null,
      "spamtrap": boolean | null,
      "suspect": boolean | null,
      "valid": boolean | null,
    },
    "provider": {
      "name": string,
      "raw_status": string | boolean | number | null,
      "raw_score": number | null,
    },
  }

Other response fields (botGeneratedEmail, companyName, displayText, domain, email, fullName, jobId, mxDomain, reason, reasonCode, validIdentity, validSMTP, validity) are in result.toolResponse.rawV2. --full-schema lists them.

Run from the CLI:
  deepline run trykitt_verify_email --input '{"email":"ada@example.com"}'

Run in a play:
  import deepline from 'deepline';
  export default async function () {
    const result = await deepline.tools.execute({
      staleAfterSeconds: 0,
      id: 'trykitt_verify_email',
      tool: 'trykitt_verify_email',
      input: {"email":"ada@example.com"},
      description: "Verify Email",
    });
    const email = result.fields.email.value;
    return { email };
  }

For more detail or examples, see deepline describe --help.
