import deepline from 'deepline';

export default async function(input: {contacts: Array<{first_name: string; last_name: string; domain: string; linkedin_url: string}>}) {
  const rows = await Promise.all(input.contacts.map(async person => {
    try {
      const result = await deepline.tools.execute({
        id: 'profile_email',
        tool: 'findymail_find_from_business_profile',
        input: {linkedin_url: person.linkedin_url},
        staleAfterSeconds: 2592000,
        description: 'Find the work email for this exact business profile.'
      });
      return {...person, email: result.fields.email.value ?? null, full_name: result.fields.full_name.value ?? null, company_domain: result.fields.company_domain.value ?? null};
    } catch (error) {
      return {...person, email: null, error: String(error)};
    }
  }));
  return {rows};
}
