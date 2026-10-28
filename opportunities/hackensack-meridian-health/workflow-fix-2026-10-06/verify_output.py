from pathlib import Path
import csv,json,re,zipfile
from lxml import etree
p=Path(__file__).resolve().parent
r=next(csv.DictReader((p/'final-results.csv').open()))
doc=p/'Cycle-1-Day-1-review-draft.docx'
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with zipfile.ZipFile(doc) as z:
 root=etree.fromstring(z.read('word/document.xml'))
 texts=[''.join(x.itertext()) for x in []]
 text='\n'.join(''.join(t.itertext()) for t in root.findall('.//w:p',ns))
 # include only Word text nodes; avoid property text
 text='\n'.join(''.join(p1.xpath('.//w:t/text()',namespaces=ns)) for p1 in root.findall('.//w:p',ns))
 footer='\n'.join(''.join(etree.fromstring(z.read(n)).xpath('//w:t/text()',namespaces=ns)) for n in z.namelist() if re.match(r'word/footer\d+\.xml$',n))
 sections=json.loads(r['section_content'])
 primary=[]; details=[]
 for sec in sections:
  for entry in sec['content'].replace('\\n','\n').split('\n\n'):
   if not entry.strip():continue
   chunks=entry.split(' | ')
   primary.append(chunks[0].strip())
   for c in chunks[1:]:
    k,sep,v=c.partition(':')
    if sep and v.strip() and k.strip() not in ('Visit relevance','Source'): details.append(v.strip())
 norm=lambda s:re.sub(r'\s+',' ',s).strip()
 flat=norm(text)
 gaps=re.findall(r'(gap-[\w-]+):',r['review_notes'])
 check={'output':json.loads(r['Edited File']), 'primary_instruction_count':len(primary), 'missing_primary_instruction_text':[s for s in primary if norm(s) not in flat], 'missing_nonempty_detail_values':[s for s in details if norm(s) not in flat], 'gap_id_count':len(gaps),'missing_gap_ids':[s for s in gaps if s not in text], 'placeholders':re.findall(r'\[[^\]\n]+\]',text),'raw_visit_enums':re.findall(r'(?<!\w)(?:selected_visit|conditional_for_selected_visit|future_visit_reminder)(?!\w)',text),'unknown_page_tokens':text.count('protocol p?'),'pipe_count':text.count('|'),'exact_height_rows':len(root.xpath('//w:trHeight[@w:hRule="exact"]',namespaces=ns)), 'negative_indents':len(root.xpath('//w:ind[number(@w:left)<0 or number(@w:right)<0 or number(@w:firstLine)<0]',namespaces=ns)), 'draft_in_body':'DRAFT' in text,'draft_in_footer':'DRAFT' in footer,'review_appendix':'Unresolved Items for Review' in text}
 (p/'output-text.txt').write_text(text)
 (p/'output-checks.json').write_text(json.dumps(check,indent=2))
 print(json.dumps(check,indent=2))
