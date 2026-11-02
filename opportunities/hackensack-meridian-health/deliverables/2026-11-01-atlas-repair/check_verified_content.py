"""Audit saved Atlas verification output; never change extracted or expected values."""
import collections, html, json, re, sys, unicodedata
from pathlib import Path

def normalize(s):
    s=html.unescape(re.sub(r'<[^>]+>', ' ', str(s)))
    s=unicodedata.normalize('NFKC', s).replace('’', "'").replace('“','"').replace('”','"')
    return re.sub(r'\s+', ' ', s).strip().lower()

def unbox(v):
    return v.get('value') if isinstance(v,dict) else v

def audit(data,source,expected):
    chunks=re.split(r'===== PDF PAGE (\d+) =====', source)
    pages={chunks[i]:normalize(chunks[i+1]) for i in range(1,len(chunks),2)}
    full=normalize(source)
    items=data.get('verified_instructions',[])+data.get('verified_timing',[])
    ids=[x.get('id') for x in items]
    by_id={x.get('id'):x for x in items}
    structural=[]
    for k,n in collections.Counter(ids).items():
        if not k or n>1: structural.append({'issue':'missing_or_duplicate_id','id':k,'count':n})
    citations=[]
    for x in items:
        if not x.get('sources'): structural.append({'issue':'no_sources','id':x.get('id')})
        for s in x.get('sources',[]):
            q=normalize(s.get('exact_quote',''))
            page=str(s.get('printed_page','')).strip()
            if not q: result='empty_quote'
            elif q in pages.get(page,''): result='literal_match_on_cited_page'
            elif q in full: result='literal_match_elsewhere_check_page'
            else: result='not_a_literal_match_check_source'
            citations.append({'id':x.get('id'),'page':page,'location':s.get('location'),'result':result,'quote':s.get('exact_quote')})
    coverage=data.get('coverage_assessment',[])
    for key in expected:
        entries=[c for c in coverage if c.get('key')==key]
        if len(entries)!=1: structural.append({'issue':'coverage_cardinality','key':key,'count':len(entries)})
        for c in entries:
            refs=[unbox(v) for v in c.get('item_ids',[])]
            if c.get('status')=='source_supported' and not refs: structural.append({'issue':'supported_without_records','key':key})
            for rid in refs:
                if rid not in by_id: structural.append({'issue':'orphan_coverage_id','key':key,'id':rid})
                elif key not in [unbox(v) for v in by_id[rid].get('coverage_keys',[])]: structural.append({'issue':'missing_backlink','key':key,'id':rid})
    for x in data.get('verified_timing',[]):
        for rid in [unbox(v) for v in x.get('instruction_ids',[])]:
            if rid not in by_id: structural.append({'issue':'orphan_timing_link','id':x.get('id'),'linked_id':rid})
    return {'scope':'Structural and literal-source checks only; not clinical validation or a measured accuracy score.', 'instruction_count':len(data.get('verified_instructions',[])), 'timing_count':len(data.get('verified_timing',[])), 'section_counts':dict(collections.Counter(x.get('section') for x in data.get('verified_instructions',[]))), 'coverage_counts':dict(collections.Counter(x.get('status') for x in coverage)), 'citation_counts':dict(collections.Counter(x['result'] for x in citations)), 'structural_issues':structural, 'citation_checks':citations, 'remaining_topics':[c for c in coverage if c.get('status')!='source_supported']}

if __name__=='__main__':
    data=json.loads(Path(sys.argv[1]).read_text())
    source=Path(sys.argv[2]).read_text()
    expected=json.loads(Path(sys.argv[3]).read_text())
    result=audit(data,source,expected)
    Path(sys.argv[4]).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['citation_checks','remaining_topics']},indent=2))
