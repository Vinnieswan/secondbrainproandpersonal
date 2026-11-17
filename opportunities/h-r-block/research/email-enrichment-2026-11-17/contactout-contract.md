contactout_linkedin_contact_info [tool]
LinkedIn Contact Info
Find personal and/or work emails (and optionally phone) from a LinkedIn profile URL, with email-only credit consumption.
Cost: 1.4 Deepline credits / $0.14 per result (managed by Deepline)
Guidance: Free ContactOut checker results are informational only; use paid reveals for authoritative LinkedIn-based email and phone discovery.
Features (deepline describe contactout_linkedin_contact_info --feature <name>[=<value>]):
  byok  Run it on your own provider credentials.

Inputs:
{
  "email_type"?: "personal" | "work" | "personal,work" | "none",  // Filter email type. `personal` returns only personal emails; `work` returns only work emails (triggers real-time verification); `personal,work` returns both; `none` returns no emails.
  "include_phone"?: boolean,  // false
  "profile": string,  // Fully formed LinkedIn profile URL. Must begin with `http` and contain `linkedin.com/in/` or `linkedin.com/pub/`.
}

Outputs:
{
  "email": string,  // person.email.value
  "linkedin": string,
  "personal_email": string,  // person.email.personal.value
  "phone": string,
}

Other response fields (company, contact_availability, country, education, email, experience, followers, full_name, headline, industry, job_function, linkedin_url, location, personal_email, phone, profile_picture_url, seniority, skills, summary, title, updated_at, work_email, work_email_status) are in result.toolResponse.rawV2. --full-schema lists them.

Run from the CLI:
  deepline run contactout_linkedin_contact_info --input '{"profile":"..."}'

Run in a play:
  import deepline from 'deepline';
  export default async function () {
    const result = await deepline.tools.execute({
      staleAfterSeconds: 0,
      id: 'contactout_linkedin_contact_info',
      tool: 'contactout_linkedin_contact_info',
      input: {"profile":"..."},
      description: "LinkedIn Contact Info",
    });
    const email = result.fields.email.value;
    return { email };
  }

For more detail or examples, see deepline describe --help.
