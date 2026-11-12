import json,re
from pathlib import Path
from reportlab.pdfbase.pdfmetrics import stringWidth
from pypdf import PdfReader,PdfWriter
from pypdf.generic import DictionaryObject,NameObject
ROOT=Path(__file__).resolve().parent
original=json.loads((ROOT/'review-form-values.json').read_text())
reader=PdfReader(ROOT/'output/pdf/DHL-Customs-Preparation-Review-Template.pdf')
writer=PdfWriter()
writer.clone_document_from_reader(reader)
acro=writer.root_object['/AcroForm'].get_object()
dr=acro['/DR'].get_object()
fonts=dr['/Font'].get_object()
for key,base in [('/Helv','/Helvetica'),('/Cour','/Courier')]:
 if key not in fonts:
  fonts[NameObject(key)]=writer._add_object(DictionaryObject({NameObject('/Type'):NameObject('/Font'),NameObject('/Subtype'):NameObject('/Type1'),NameObject('/BaseFont'):NameObject(base)}))
values={}
checks=[]
for page in writer.pages:
 for ref in page.get('/Annots',[]):
  widget=ref.get_object()
  if widget.get('/Subtype')!='/Widget':continue
  parent=widget.get('/Parent')
  parent=parent.get_object() if parent else {}
  name=widget.get('/T',parent.get('/T'))
  da=str(widget.get('/DA',parent.get('/DA','/Helv 10 Tf')))
  match=re.search(r'/([^ ]+)\s+([\d.]+)\s+Tf',da)
  font='Courier' if match and match[1].lower().startswith('cour') else 'Helvetica'
  size=float(match[2]) if match else 10
  rect=list(map(float,widget['/Rect']))
  width=rect[2]-rect[0]-7
  lines=[]
  for paragraph in original[name].split('\n'):
   if not paragraph:lines.append('');continue
   current=''
   for word in paragraph.split():
    candidate=(current+' '+word).strip()
    if current and stringWidth(candidate,font,size)>width:
     lines.append(current);current=word
    else:current=candidate
   lines.append(current)
  value='\n'.join(lines)
  assert ' '.join(value.split())==' '.join(original[name].split())
  maxwidth=max((stringWidth(x,font,size) for x in lines),default=0)
  assert maxwidth<=width+0.1,(name,maxwidth,width)
  height=len(lines)*size*1.2
  assert height<=rect[3]-rect[1]-3,(name,height,rect)
  values[name]=value
  checks.append({'field':name,'font':font,'font_size':size,'line_count':len(lines),'max_line_width':maxwidth,'available_width':width,'estimated_height':height,'available_height':rect[3]-rect[1]})
assert set(values)==set(writer.get_fields())
writer.update_page_form_field_values(None,values,auto_regenerate=False)
target=ROOT/'output/pdf/DHL-A01-Preparation-Review.pdf'
with target.open('wb') as f:writer.write(f)
check=PdfReader(target)
assert len(check.pages)==2
assert all(check.get_fields()[k].get('/V')==v for k,v in values.items())
widgets=[]
for page in check.pages:
 for ref in page.get('/Annots',[]):
  x=ref.get_object()
  if x.get('/Subtype')!='/Widget':continue
  parent=x.get('/Parent')
  parent=parent.get_object() if parent else {}
  name=x.get('/T',parent.get('/T'))
  assert x.get('/V',parent.get('/V'))==values[name]
  assert x.get('/AP',{}).get('/N')
  widgets.append(name)
assert sorted(widgets)==sorted(values)
assert not re.search(r'synthetic|demonstration|specimen|\bdemo\b|fixture|test packet','\n'.join(p.extract_text() for p in check.pages),re.I)
(ROOT/'review-pdf-qa.json').write_text(json.dumps({'render_provenance':'Local form fill of verified Atlas review_form; line wrapping changes formatting only. Native Edit output remains separately in Atlas.','canonical_values_verified':len(values),'widgets_verified':len(widgets),'layout_checks':checks,'formatted_values':values},indent=2)+'\n')
print(json.dumps({'path':str(target),'canonical_fields':len(values),'widgets':len(widgets),'layout_checks_passed':len(checks)}))
