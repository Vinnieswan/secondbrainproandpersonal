import deepline from 'deepline';
export default async function(input: {contacts: Array<{first_name:string;last_name:string;domain:string;linkedin_url:string}>}) {
 const rows=await Promise.all(input.contacts.map(async person=>{
  try {
   const r=await deepline.tools.execute({id:'datagma_email',tool:'datagma_find_email',input:{first_name:person.first_name,last_name:person.last_name,domain:person.domain,linkedInSlug:person.linkedin_url.replace(/\/$/,'').split('/').pop()!},staleAfterSeconds:2592000,description:'Find a verified work email at the researched employer.'});
   return {...person,email:r.fields.email.value??null,email_status:r.fields.email_status.value??null,company_domain:r.fields.company_domain.value??null};
  } catch(error){return {...person,email:null,error:String(error)};}
 }));return {rows};
}