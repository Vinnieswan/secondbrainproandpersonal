from pathlib import Path
import json
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
base=Path(__file__).resolve().parent.parent
data=json.loads((base/'source/report-content.json').read_text())
d=Document()
s=d.sections[0]
s.page_width=Inches(8.5); s.page_height=Inches(11)
s.top_margin=Inches(.62); s.bottom_margin=Inches(.62)
s.left_margin=Inches(.75); s.right_margin=Inches(.75)
normal=d.styles['Normal']
normal.font.name='Calibri'; normal.font.size=Pt(10.5)
normal.paragraph_format.space_after=Pt(7)
normal.paragraph_format.line_spacing=1.04
for name,size,color in [('Title',25,'143B4D'),('Heading 1',22,'143B4D'),('Heading 2',12,'187D83')]:
 st=d.styles[name]; st.font.name='Calibri'; st.font.size=Pt(size); st.font.color.rgb=RGBColor.from_string(color)
 st.paragraph_format.space_before=Pt(10); st.paragraph_format.space_after=Pt(5)
d.core_properties.title='Justworks Account Handoff and Expansion Plan'
d.core_properties.subject='Account history, stakeholder map and evidence-based expansion strategy'
d.core_properties.author='Reducto'
def link(p,label,url):
 rel=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
 h=OxmlElement('w:hyperlink');h.set(qn('r:id'),rel)
 run=OxmlElement('w:r');rp=OxmlElement('w:rPr')
 c=OxmlElement('w:color');c.set(qn('w:val'),'187D83');rp.append(c)
 run.append(rp);t=OxmlElement('w:t');t.text=label;run.append(t);h.append(run);p._p.append(h)
for i,page in enumerate(data['pages']):
 if i: d.add_page_break()
 d.add_paragraph(page['title'], 'Title' if i==0 else 'Heading 1')
 p=d.add_paragraph(page['subtitle']);p.paragraph_format.space_after=Pt(14)
 for run in p.runs:run.font.color.rgb=RGBColor.from_string('68777C');run.font.size=Pt(10)
 for block in page['blocks']:
  kind,txt=block[:2]
  if kind=='h':d.add_paragraph(txt,'Heading 2')
  elif kind=='link':
   p=d.add_paragraph();p.paragraph_format.space_after=Pt(8);link(p,txt,block[2])
  else:
   for line in txt.split('\n\n'):
    p=d.add_paragraph(line,'List Bullet' if kind=='b' else 'Normal')
    if kind=='lead':
     for run in p.runs:run.bold=True;run.font.size=Pt(11)
for el in list(d.styles.element.iter(qn('w:pBdr'))):
 el.getparent().remove(el)
for el in list(d.element.iter(qn('w:pBdr'))):
 el.getparent().remove(el)
d.save(base/'Justworks - Reducto POV.docx')
print(base/'Justworks - Reducto POV.docx')

