from pathlib import Path
import re, shutil
from copy import deepcopy
from docx import Document
from docx.shared import Pt, Inches
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
p=Path(__file__).resolve().parent
src=p/'workflow-generated-raw.docx'
if not src.exists():shutil.copyfile(p/'Cycle-1-Day-1-review-draft.docx',src)
d=Document(src)
# Edit writes multiline payloads as runs with breaks; split them into real Word paragraphs.
for para in list(d.paragraphs)+[p1 for table in d.tables for row in table.rows for cell in row.cells for p1 in cell.paragraphs]:
 text=para.text
 if '\n' not in text and '**' not in text:continue
 if not ('**' in text or 'gap-' in text or 'BG-C0979-101:' in text):continue
 lines=text.split('\n'); parent=para._p.getparent(); at=parent.index(para._p)
 for line in lines:
  if not line.strip(): continue
  el=OxmlElement('w:p');parent.insert(at,el);at+=1
  from docx.text.paragraph import Paragraph
  new=Paragraph(el,para._parent)
  clean=line.replace('**','')
  run=new.add_run(clean);run.font.name='Arial';run.font.size=Pt(10)
  fmt=new.paragraph_format;fmt.left_indent=Inches(0);fmt.right_indent=Inches(0);fmt.first_line_indent=Inches(0);fmt.space_after=Pt(4);fmt.space_before=Pt(0);fmt.keep_together=True
  if line.startswith('**') or clean=='Unresolved Items for Review':
   run.bold=True;fmt.keep_with_next=True;fmt.space_before=Pt(6)
  if clean=='Unresolved Items for Review':fmt.page_break_before=True;run.font.size=Pt(12)
  if clean.startswith('gap-'):fmt.space_after=Pt(6)
 parent.remove(para._p)
# Keep section labels with their first instruction.
for table in d.tables:
 for row in table.rows:
  for cell in row.cells:
   for i,para in enumerate(cell.paragraphs):
    if para.text.strip() and any(r.bold for r in para.runs):para.paragraph_format.keep_with_next=True
# Remove surplus empty fill paragraphs that otherwise spill an empty row onto a new page.
for row in d.tables[1].rows:
 if len(row.cells[-1].text)<400:
  row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
 cell=row.cells[-1]
 for para in list(cell.paragraphs):
  if not para.text.strip() and len(cell.paragraphs)>1:cell._tc.remove(para._p)
 for para in cell.paragraphs:
  if para.text.strip()=='Drug Administration':para.paragraph_format.page_break_before=True
# Stable, explicit draft label in the footer without altering the hospital footer content.
for section in d.sections:
 f=section.footer
 if not any('DRAFT' in p1.text for p1 in f.paragraphs):
  para=f.add_paragraph('DRAFT — FOR REVIEW');para.alignment=1
  para.paragraph_format.space_before=Pt(0);para.paragraph_format.space_after=Pt(0)
  for r in para.runs:r.bold=True;r.font.size=Pt(8)
d.save(p/'Cycle-1-Day-1-review-draft.docx')
