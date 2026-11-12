from pathlib import Path
import json, csv, re
from collections import Counter
from outreach_strategy import STRATEGY

BASE = Path('/private/tmp/reducto_hrblock_20261112')
ACCOUNT = Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/h-r-block')
OUT = ACCOUNT / 'outputs' / '01a1d11b-073d-7b50-9eb0-a3ee1d454e40'
SOURCE = ACCOUNT / 'sources' / 'prospecting' / '2026-11-12'
DATE = '2026-11-12'

def read(name):
    return json.loads((BASE / name).read_text())

def contacts(value):
    return value.get('contacts', []) if isinstance(value, dict) else value

def key(name):
    name = name.lower().strip()
    aliases = {'vinayak kamat':'vin kamat', 'benjamin kite':'ben kite', 'christopher linderwell':'chris linderwell', 'jessi pearcy':'jessica pearcy', 'kyledonaldson':'kyle donaldson', 'john rajan':'rajan john', 'maria clarissa fiolita 房珊珊':'maria clarissa fionalita 房珊珊', 'aditya ajith':'aditya ajith'}
    return aliases.get(name,name)

def export_csv(path, fields, rows):
    with path.open('w',newline='',encoding='utf-8-sig') as handle:
        writer=csv.DictWriter(handle,fieldnames=fields,extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    SOURCE.mkdir(parents=True, exist_ok=True)
    master={}
    raw=read('track_a_master.json')
    nooks=read('nooks-prospects.json')['data']
    for c in raw:
        k=key(c['full_name'])
        master[k]={'name':c['full_name'],'title':c.get('title',''),'company':'H&R Block','domain':'hrblock.com','location':c.get('location',''),'linkedin_url':c.get('linkedin_url',''),'source_url':'','source_date':'','icp_evidence':'title only','work_evidence':'Deepline title and employer match only; see later research if available.','current_employer_status':'Unverified','caveats':'Provider result requires role and fit verification.','tracks':['Deepline'],'deepline_run_ids':[c['deepline_run_id']],'run_urls':[c['run_url']],'provider_names':[c['full_name']],'additional_sources':[],'group':c['group']}
    for c in nooks:
        k=key(c['name'])
        m=master.setdefault(k,{'name':c['name'],'title':c.get('title') or 'Unverified','company':'H&R Block','domain':'hrblock.com','location':'','linkedin_url':c.get('linkedInUrl') or '','source_url':'','source_date':'','icp_evidence':'title only','work_evidence':'Nooks account record only. This Nooks-only candidate was not individually qualified for the final 50.','current_employer_status':'Unverified','caveats':'CRM/account association is not current-employer or responsibility verification.','tracks':[],'deepline_run_ids':[],'run_urls':[],'provider_names':[],'additional_sources':[]})
        m.setdefault('tracks',[]).append('Nooks')
        m['nooks_id']=c['id']
        m['nooks_status']='Active event sequence: coordinate with James Gashi' if c.get('sequenceStates') else 'Existing Nooks account record; no active enrollment returned'
        m['nooks_updated_at']=c.get('updatedAt','')
    for filename in ['track_b.json','ai_evidence.json','product_engineering_evidence.json','existing_evidence.json','parent_evidence.json']:
        for c in contacts(read(filename)):
            k=key(c['name']); old=master.get(k,{})
            urls=old.get('additional_sources',[])
            if old.get('source_url') and old.get('source_url')!=c.get('source_url'):
                urls=urls+[{'url':old['source_url'],'date':old.get('source_date',''),'evidence':old.get('work_evidence','')}]
            tracks=old.get('tracks',[])+['Web evidence' if not c.get('primary_evidence_path') else 'Account email evidence']
            merged={**old,**c}
            merged['icp_evidence']=c.get('icp_evidence') or c.get('evidence_class') or old.get('icp_evidence','title only')
            merged['additional_sources']=urls+c.get('additional_sources',[])
            merged['tracks']=list(dict.fromkeys(tracks))
            merged['deepline_run_ids']=old.get('deepline_run_ids',[])
            merged['run_urls']=old.get('run_urls',[])
            master[k]=merged
    # Preserve providers' rejected matches as audit records, never as qualified selections.
    rejected_count=0
    for group in ['ai_leaders','ai_builders','product','engineering','data','innovation']:
        for c in read(group+'.json').get('rejected_candidates',[]):
            rejected_count+=1;k=key(c.get('full_name',''))
            if not k:continue
            if k not in master:
                master[k]={'name':c.get('full_name'),'title':c.get('title',''),'company':'H&R Block','domain':'hrblock.com','location':'','linkedin_url':c.get('linkedin_url',''),'source_url':'','source_date':'','icp_evidence':'title only','work_evidence':'Provider-rejected candidate.','current_employer_status':'Unverified','caveats':c.get('miss_reason','role mismatch'),'tracks':['Deepline rejected'],'deepline_run_ids':[read(group+'-receipt.json')['id']],'run_urls':[],'additional_sources':[],'decision':'exclude: provider role mismatch'}
    for c in read('parent_exclusions.json'):
        k=key(c['name']);m=master.setdefault(k,{'name':c['name'],'title':'Unverified','company':'H&R Block','domain':'hrblock.com','location':'','linkedin_url':'','tracks':['Web evidence'],'deepline_run_ids':[],'run_urls':[],'additional_sources':[],'icp_evidence':''})
        m['decision']='hold' if 'queue' in c['reason'] or c['name']=='Mike Brown' else 'exclude'
        m['work_evidence']=c['reason'];m['source_url']=c['url'];m['source_date']='undated; accessed '+DATE;m['current_employer_status']='Unverified' if m['decision']=='hold' else 'No';m['caveats']=c['reason']
    profiles={'Scott Manuel':'srmanuel','Bernard Jansen':'bjjansen','Andy Phillips':'andrewkphillips','John Towle':'john-towle','Monika Mehrotra':'monikamehrotra','Tiffany Mason':'tiffany-mason-cpa-a617a61'}
    for name,slug in profiles.items():
        m=master[key(name)];m['linkedin_url']='https://www.linkedin.com/in/'+slug
        m['additional_sources'].append({'url':m['linkedin_url'],'date':'undated; accessed '+DATE,'evidence':'Individually matched indexed profile or authored post; work attribution remains in the primary research source.'})
    master[key('Phillip Miller')]['additional_sources'].append({'url':'https://www.linkedin.com/posts/rein-security_its-been-more-than-2-days-since-we-talked-activity-7463183339525636096-FJqi','date':'undated; accessed '+DATE,'evidence':'Vendor webinar announcement identifies him as Global CISO and discusses real-time governance of agentic AI applications.'})
    master[key('Monika Mehrotra')]['additional_sources'].append({'url':'https://www.linkedin.com/posts/hrb-india_techleadership-collaborativegrowth-innovationculture-activity-7391006899967758336-hFcN','date':'undated; accessed '+DATE,'evidence':'Company India account corroborates SVP Operations and Technology title during leadership visit.'})
    # Prevent an unresearched, implausible title record from entering the selected list.
    if 'murphy tailor' in master:
        master['murphy tailor']['decision']='identity hold'
        master['murphy tailor']['caveats']='Uncorroborated provider identity; no reliable current work evidence. Not selected.'
    selected=[]
    assert len(STRATEGY)==50
    for priority,(name,lane,why,opener,question) in enumerate(STRATEGY,1):
        k=key(name); assert k in master,name
        c=master[k];c['name']=name;c['priority']=priority;c['lane']=lane;c['why_reach_out']=why;c['opening_angle']=opener;c['discovery_question']=question;c['selected']=True
        c['icp_rank']=priority if priority<=10 else None
        c['icp_reasoning']=c['icp_evidence']+': '+why
        c['outreach_status']='Coordinate existing relationship' if name in ['Bob Crawford','Nicole Chang','Nathan Rigney'] else ('Confirm title and scope first' if c['icp_evidence']!='sourced' else 'Research-supported discovery')
        c['source_date']=c.get('source_date') or 'undated; accessed '+DATE
        if c.get('primary_evidence_path'):c['source_url']=c['primary_evidence_path']
        c['nooks_status']=c.get('nooks_status','Not matched in the 24-record Nooks account snapshot')
        c['retrieved_at']=DATE
        c['current_employer_status']=c.get('current_employer_status','Unverified')
        assert c['current_employer_status']!='No',name
        assert c.get('source_url') or c['icp_evidence']=='title only',name
        if c['icp_evidence']=='title only':
            c['source_url']='' # Identity sources remain in additional_sources, not work-evidence field.
        selected.append(c)
    assert len({c['name'] for c in selected})==50
    assert all(c['icp_evidence']!='title only' for c in selected[:5])
    for k,c in master.items():
        if not c.get('selected'):
            decision=c.get('decision','')
            if c.get('current_employer_status')=='No' or 'exclude' in decision or c.get('recommend_include') is False or c.get('include_candidate') is False:
                c['selection_status']='Excluded / hold'
            elif 'hold' in decision or c.get('current_employer_status')!='Yes':c['selection_status']='Verification hold'
            else:c['selection_status']='Bench / lower relevance'
        else:c['selection_status']='Selected'
        c['icp_reasoning']=c.get('icp_reasoning',(c.get('icp_evidence') or 'title only')+': '+c.get('work_evidence',''))
    # Make undated/publication boundaries explicit rather than substituting crawl timestamps.
    for c in master.values():
        c['source_date']=c.get('source_date') or ('undated; accessed '+DATE if c.get('source_url') else '')
        c['title_match']='No' if 'provider role mismatch' in c.get('decision','') or c['name']=='Sydney Myers' else ('Yes' if c.get('selected') else 'Unverified')
        c['role_check']='Confirm current title/scope' if re.search(r'older|historical|12 months|conflict|reconfirm|unverified|provider|title to confirm|title wording',c.get('caveats',''),re.I) else 'Current work/affiliation supported; workflow ownership to discover'
    rows=[]
    fields=['Priority','Name','Title','Team / conversation','Why reach out','Opening angle (draft)','Discovery question','Evidence class','Research findings','Evidence URL','Source date','LinkedIn URL','Current employer','Role check / caveats','Nooks status','Date researched']
    for c in selected:
        rows.append(dict(zip(fields,[c['priority'],c['name'],c['title'],c['lane'],c['why_reach_out'],c['opening_angle'],c['discovery_question'],c['icp_evidence'],c['work_evidence'],c.get('source_url',''),c['source_date'],c.get('linkedin_url',''),c['current_employer_status'],c.get('caveats',''),c['nooks_status'],DATE])))
    export_csv(OUT/'hrblock-50-contacts.csv',fields,rows)
    auditfields=['Company','Domain','Name','Title','Location','Source','Source URL','Source Date','LinkedIn URL','Currently at Company','Title Match','ICP Rank','ICP Evidence','ICP Reasoning','Notes','Deepline Run ID','Selection Status']
    audit=[]
    for c in sorted(master.values(),key=lambda c:(not c.get('selected',False),c.get('priority',999),c['name'])):
        audit.append(dict(zip(auditfields,['H&R Block','hrblock.com',c['name'],c.get('title',''),c.get('location',''),'; '.join(c.get('tracks',[])),c.get('source_url',''),c.get('source_date',''),c.get('linkedin_url',''),c.get('current_employer_status','Unverified'),c['title_match'],c.get('icp_rank') or '',c.get('icp_evidence',''),c['icp_reasoning'],c.get('caveats',''),'; '.join(c.get('deepline_run_ids',[])),c['selection_status']])))
    export_csv(OUT/'hrblock-contact-audit.csv',auditfields,audit)
    classes=Counter(c['icp_evidence'] for c in selected)
    finalbalance=read('balance-after-discovery.json')['balance']
    metadata={'retrieved_at':DATE,'deepline_start_balance':9487.976,'deepline_end_balance':finalbalance,'measured_deepline_spend':round(9487.976-finalbalance,3),'run_count':7,'deepline_returned_rows':50,'deepline_unique_profile_candidates':45,'deepline_rejected_rows':rejected_count,'nooks_account_id':'25d2c52f-ec2f-4b2e-bd94-454c09915621','nooks_account_records':24,'nooks_emails_returned':1,'nooks_notes_returned':0,'nooks_calls_returned':0,'nooks_searchcalls_error':'INVALID_ARGUMENT; export listcalls succeeded with empty page','audit_unique_people':len(master),'selected':50,'selected_evidence_counts':dict(classes),'selected_nooks_matches':sum(bool(c.get('nooks_id')) for c in selected),'top10_evidence_counts':dict(Counter(c['icp_evidence'] for c in selected[:10])),'selection_counts':dict(Counter(c['selection_status'] for c in master.values())),'scope':'Research only. No messages, contact-detail enrichment, CRM edits or sequence enrollments.'}
    (OUT/'hrblock-research-master.json').write_text(json.dumps({'metadata':metadata,'selected':selected,'audit':list(master.values())},indent=2,ensure_ascii=False))
    (BASE/'final-selected.json').write_text(json.dumps(selected,indent=2,ensure_ascii=False))
    (BASE/'export-rows.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False))
    (BASE/'final-metadata.json').write_text(json.dumps(metadata,indent=2))
    state=read('state.json');state.update({'stage':'ranking','credits':{'start_balance':9487.976,'end_balance':finalbalance,'spent':{'discovery':metadata['measured_deepline_spend']}},'metadata':metadata})
    (BASE/'state.json').write_text(json.dumps(state,indent=2))
    print(json.dumps(metadata,indent=2))

if __name__ == '__main__':main()
