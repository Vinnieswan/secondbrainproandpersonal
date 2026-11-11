import deepline from 'deepline';
/** @mermaid
flowchart TD
  A[Search Marsh role groups] --> B[Retain names titles and evidence]
*/
export default async function(input: { searches: { label: string; included_names?: string[]; title_filters?: {name:string;filter:string}[]; page_size:number }[] }) {
  // @mermaid-node B out:"results"
  const results = [];
  for (const search of input.searches) {
    const {label,...filters}=search;
    // @mermaid-node A out:"result"
    const result = await deepline.tools.execute({
      id: 'marsh_contacts', tool:'search_contact', staleAfterSeconds:0,
      input:{domain:'marsh.com',free_only:true,page_number:1,...filters},
      description:'Find current Marsh contacts and retain provider evidence'
    });
    results.push({label,response:result.toolResponse.rawV2});
  }
  return { results };
}

