from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from docx import Document
import json,re,hashlib
BASE=Path(__file__).parent
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','r':'http://schemas.openxmlformats.org/package/2006/relationships'}
results=json.loads((BASE.parent/'final-project-determinations.json').read_text())['rows']
by_project={r['result']['project_permit'].split(' | ')[0]:r['result'] for r in results}
reports=[]
for p in sorted((BASE/'reports').glob('*.docx')):
 doc=Document(p);text='\n'.join(par.text for par in doc.paragraphs)+'\n'+'\n'.join(par.text for t in doc.tables for row in t.rows for c in row.cells for par in c.paragraphs)
 project=next((name for name in sorted(by_project,key=len,reverse=True) if name in text),None)
 expected=by_project.get(project,{})
 with ZipFile(p) as z:
  headers=[n for n in z.namelist() if re.match(r'word/header\d+\.xml$',n)]
  header_image=any(b'drawing' in z.read(n) or b'pict' in z.read(n) for n in headers)
  hyperlinks=[]
  for name in z.namelist():
   if name.endswith('.rels'):
    tree=etree.fromstring(z.read(name))
    hyperlinks += [x.get('Target') for x in tree if (x.get('Type') or '').endswith('/hyperlink')]
  borderless=True
  for name in ['word/document.xml','word/styles.xml']:
   if name in z.namelist():
    tree=etree.fromstring(z.read(name))
    if name.endswith('styles.xml'):
     for style in tree.xpath('//w:style[@w:styleId="Title"]',namespaces=NS):
      if style.xpath('.//w:pBdr',namespaces=NS):borderless=False
  media={n:hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith('word/media/')}
 provisions=[o['provision'] for o in expected.get('priority_requirements',[])]
 missing=[v for v in provisions if v not in text]
 report={'file':p.name,'project_identified':project,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'placeholder_tokens':re.findall(r'\{\{[^}]+\}\}',text),'header_image_present':header_image,'title_borderless':borderless,'required_provisions_missing':missing,'determination_present':expected.get('determination','UNMATCHED') in text,'official_hyperlinks':len([u for u in hyperlinks if 'oregon.gov/energy/facilities' in (u or '')]),'atlas_hyperlinks':len([u for u in hyperlinks if 'workflows.reducto.ai' in (u or '')]),'media_count':len(media),'word_count':len(text.split())}
 reports.append(report)
 (BASE/'qa').mkdir(exist_ok=True);(BASE/'qa'/f'{p.stem}.txt').write_text(text)
(BASE/'qa/structural-review.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(reports,ensure_ascii=False,indent=2))
