import deepline from 'deepline';
export default async function(input: {contacts: Array<{first_name:string;last_name:string;domain:string;linkedin_url:string}>}) {
 const rows=await Promise.all(input.contacts.map(async person=>{
  try {
   const r=await deepline.tools.execute({id:'prospeo_email',tool:'prospeo_enrich_person',input:{first_name:person.first_name,last_name:person.last_name,company_domain:person.domain,linkedin_url:person.linkedin_url,only_verified_email:true,enrich_mobile:false},staleAfterSeconds:2592000,description:'Find a verified work email for this exact researched person.'});
   return {...person,email:r.fields.email.value??null,email_status:r.fields.email_status.value??null,company_domain:r.fields.company_domain.value??null,full_name:r.fields.full_name.value??null};
  } catch(error){return {...person,email:null,error:String(error)};}
 }));return {rows};
}