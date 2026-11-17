import deepline from 'deepline';
export default async function(input: {contacts: Array<{first_name:string;last_name:string;domain:string;linkedin_url:string}>}) {
 const rows=await Promise.all(input.contacts.map(async person=>{
  try {
   const r=await deepline.tools.execute({id:'findymail_name',tool:'findymail_find_from_name',input:{domain:person.domain,name:person.first_name+' '+person.last_name},staleAfterSeconds:2592000,description:'Find a verified work email for the researched full name at Marsh.'});
   return {...person,email:r.fields.email.value??null,company_domain:r.fields.company_domain.value??null,full_name:r.fields.full_name.value??null};
  } catch(error){return {...person,email:null,error:String(error)};}
 }));return {rows};
}