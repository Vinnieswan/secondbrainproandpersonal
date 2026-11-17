fullenrich_get_result [tool]
Get Result
Get the emails and phone numbers found for a contact enrichment batch you started earlier, by its ID.
Cost: Free
Guidance: Submit enrichment and reverse-email jobs asynchronously, then poll the matching get-result endpoint. Use people/company search for synchronous prospecting.
Features (deepline describe fullenrich_get_result --feature <name>[=<value>]):
  byok  Run it on your own provider credentials.

Inputs:
{
  "enrichment_id": string,
  "forceResults"?: boolean,  // Default = False. This parameter forces the API to return what has been found so far, even if the enrichment is not finished. This may result in missing information and is not recommended for regular use.
}

Outputs:
{
  "data": Data[],
  "people": Data[],
  "company_domain": string,  // company.domain.value
  "email": string,  // person.email.value
  "first_name": string,  // person.name.first.value
  "full_name": string,  // person.name.full.value
  "last_name": string,  // person.name.last.value
  "linkedin": string,
  "personal_email": string,  // person.email.personal.value
  "phone": string,
  "title": string,  // person.job.title.value
}

Types:
  Data = {
    "contact_info"?: MostProbablePhonePhones,
    "custom"?: Record<string, string>,
    "input"?: object,
    "profile"?: object,
  }
  MostProbablePhonePhones = {
    "most_probable_phone"?: MostProbablePhone | null,
    "phones"?: MostProbablePhone[],
  }
  MostProbablePhone = {
    "connect_rate"?: string,
    "line_status"?: string,
    "line_type"?: string,
    "number"?: string,
    "ownership_match"?: string,
    "ownership_match_confidence"?: number,
    "region"?: string,
  }

Other response fields (data, id, name, status) are in result.toolResponse.rawV2. --full-schema lists them.

Run from the CLI:
  deepline run fullenrich_get_result --input '{"enrichment_id":"..."}'

Run in a play:
  import deepline from 'deepline';
  export default async function () {
    const result = await deepline.tools.execute({
      staleAfterSeconds: 0,
      id: 'fullenrich_get_result',
      tool: 'fullenrich_get_result',
      input: {"enrichment_id":"..."},
      description: "Get Result",
    });
    const data = result.fields.data.values;
    return { data };
  }

For more detail or examples, see deepline describe --help.
