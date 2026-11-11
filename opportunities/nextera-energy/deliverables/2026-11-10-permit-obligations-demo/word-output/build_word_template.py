from pathlib import Path
import json,copy,re
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH,WD_BREAK,WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

BASE=Path(__file__).parent
ACCOUNT=BASE.parents[2]
ATLAS='https://workflows.reducto.ai/workflows/nextera-wheatridge-iii-permit-obligations-review-demo?tab=spreadsheet&table=af72e060-de39-461f-8116-9b4827622e26'

def font(style,size,bold=False):
 style.font.name='Arial';style.font.size=Pt(size);style.font.bold=bold;style.font.italic=False;style.font.color.rgb=RGBColor(0,0,0)
 style._element.get_or_add_rPr().rFonts.set(qn('w:ascii'),'Arial');style._element.rPr.rFonts.set(qn('w:hAnsi'),'Arial')

def p(text='',style=None):
 para=doc.add_paragraph(text,style)
 para.paragraph_format.widow_control=True
 return para

def label(name,token,style='Body Text'):
 para=p('',style);para.add_run(name+' ').bold=True;para.add_run('{{'+token+'}}');return para

def field(run,name):
 f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),name);run._r.addnext(f)

def hyperlink(para,label,url):
 h=OxmlElement('w:hyperlink');h.set(qn('r:id'),para.part.relate_to(url,RT.HYPERLINK,is_external=True))
 r=OxmlElement('w:r');pr=OxmlElement('w:rPr');color=OxmlElement('w:color');color.set(qn('w:val'),'006AA6');pr.append(color);r.append(pr)
 t=OxmlElement('w:t');t.text=label;r.append(t);h.append(r);para._p.append(h)

def section(title):
 h=p(title,'Heading 1');h.paragraph_format.page_break_before=True;return h

def shade(cell,fill):
 sh=OxmlElement('w:shd');sh.set(qn('w:fill'),fill);cell._tc.get_or_add_tcPr().append(sh)

doc=Document();sec=doc.sections[0]
sec.page_width=Inches(8.5);sec.page_height=Inches(11)
sec.top_margin=Inches(1.14);sec.bottom_margin=Inches(.68);sec.left_margin=sec.right_margin=Inches(.72)
sec.header_distance=Inches(.36);sec.footer_distance=Inches(.32)
for name,size,bold in [('Normal',11,False),('Body Text',10.5,False),('Title',29,True),('Subtitle',17,False),('Heading 1',18,True),('Heading 2',12,True),('Caption',9,False)]:
 st=doc.styles[name];font(st,size,bold)
 st.paragraph_format.space_after=Pt(6);st.paragraph_format.line_spacing=1.08
for name in ['Heading 1','Heading 2']:
 doc.styles[name].paragraph_format.keep_with_next=True;doc.styles[name].paragraph_format.space_before=Pt(12)
doc.styles['Heading 1'].paragraph_format.space_after=Pt(10)
doc.styles['Heading 2'].paragraph_format.space_before=Pt(12);doc.styles['Heading 2'].paragraph_format.space_after=Pt(4)
doc.styles['Title'].paragraph_format.line_spacing=1.02;doc.styles['Title'].paragraph_format.space_after=Pt(12)
doc.styles['Subtitle'].paragraph_format.space_after=Pt(18)
doc.styles['Caption'].paragraph_format.space_after=Pt(6)
# Remove inherited theme decorations and tab stops.
for st in doc.styles:
 for el in list(st._element.xpath('.//w:pBdr')):
  el.getparent().remove(el)
 for rf in st._element.xpath('.//w:rFonts'):
  for attr in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:
   rf.attrib.pop(qn('w:'+attr),None)
for name in ['Header','Footer']:
 doc.styles[name].paragraph_format.tab_stops.clear_all()
# Actual company logo in every page header, embedded without image modification.
h=sec.header.paragraphs[0];h.paragraph_format.tab_stops.add_tab_stop(Inches(7.06),WD_TAB_ALIGNMENT.RIGHT)
h.paragraph_format.space_after=Pt(0)
r=h.add_run();r.add_picture(str(BASE/'assets/nextera-energy-official-logo.png'),width=Inches(1.32))
for el in r._r.xpath('.//wp:docPr'):el.set('descr','NextEra Energy logo')
r=h.add_run('\tPERMITTING AND PROJECT DELIVERY');r.font.name='Arial';r.font.size=Pt(8);r.font.color.rgb=RGBColor(0,0,0)
f=sec.footer.paragraphs[0];f.paragraph_format.tab_stops.add_tab_stop(Inches(7.06),WD_TAB_ALIGNMENT.RIGHT)
r=f.add_run('NextEra permitting demonstration  |  November 10 2026\t');r.font.name='Arial';r.font.size=Pt(8);r.font.color.rgb=RGBColor(0,0,0)
r=f.add_run('Page ');r.font.size=Pt(8);field(r,'PAGE')

p('Permit requirements\ndetermination','Title')
p('{{project_name}}','Subtitle')
p('{{project_context}}','Body Text')
p('{{determination}}','Heading 1')
p('{{summary}}')
p('Next action','Heading 2');p('{{next_action}}')
t=doc.add_table(rows=2,cols=3);t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
for i,(head,key) in enumerate([('SOURCE DOCUMENTS','document_count'),('REQUIREMENT CANDIDATES','candidate_count'),('OPEN QUESTIONS','question_count')]):
 t.columns[i].width=Inches(7.06/3)
 for c in [t.cell(0,i),t.cell(1,i)]:
  c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
  tcpr=c._tc.get_or_add_tcPr();m=OxmlElement('w:tcMar')
  for side in ['top','left','bottom','right']:
   a=OxmlElement('w:'+side);a.set(qn('w:w'),'110');a.set(qn('w:type'),'dxa');m.append(a)
  tcpr.append(m)
 t.cell(0,i).text=head;shade(t.cell(0,i),'164D68')
 t.cell(1,i).text='{{'+key+'}}';shade(t.cell(1,i),'F1F6F8')
 for j in [0,1]:
  par=t.cell(j,i).paragraphs[0];par.alignment=WD_ALIGN_PARAGRAPH.CENTER;par.paragraph_format.space_after=Pt(0)
  for run in par.runs:
   run.font.name='Arial';run.font.size=Pt(8 if j==0 else 17);run.font.bold=j==1;run.font.color.rgb=RGBColor.from_string('FFFFFF' if j==0 else '000000')
rowpr=t.rows[0]._tr.get_or_add_trPr();rep=OxmlElement('w:tblHeader');rowpr.append(rep)
p('Candidate counts preserve source versions and potential duplicates. This report highlights priority requirements; the complete register remains available in Atlas.','Caption')
par=p('', 'Body Text');hyperlink(par,'Open the complete requirements register',ATLAS)
p('This is an AI generated packet assessment for inspection. It does not record human approval, establish compliance, or determine that a requirement has been completed.','Caption')

section('Priority requirements')
p('Timing, applicability and source references are retained for each selected requirement. Use the complete register for all extracted candidates.','Body Text')
for i in range(1,9):
 p('{{req_'+str(i)+'_heading}}','Heading 2')
 p('{{req_'+str(i)+'_action}}').paragraph_format.keep_with_next=True
 label('Timing and trigger','req_'+str(i)+'_timing').paragraph_format.keep_with_next=True
 label('Applicability and exceptions','req_'+str(i)+'_scope').paragraph_format.keep_with_next=True
 label('Evidence and responsible party','req_'+str(i)+'_evidence').paragraph_format.keep_with_next=True
 label('Source','req_'+str(i)+'_source','Caption')

section('Questions and amendment relationships')
p('These questions identify the specific information or interpretation needed to refine the register.','Body Text')
for i in range(1,6):
 p('{{question_'+str(i)+'_heading}}','Heading 2')
 p('{{question_'+str(i)+'_text}}')
 label('Evidence','question_'+str(i)+'_evidence','Body Text')
 label('Next step','question_'+str(i)+'_next','Body Text')

section('Source documents and coverage')
for i in range(1,6):
 p('{{source_'+str(i)+'_title}}','Heading 2')
 p('{{source_'+str(i)+'_metadata}}','Body Text')
 p('{{source_'+str(i)+'_coverage}}','Body Text')
 p('{{source_'+str(i)+'_link}}','Caption')
p('Packet limitations','Heading 2');p('{{packet_limitations}}','Body Text')
par=p('Full register and source files: ','Body Text');hyperlink(par,'Open this project in Atlas',ATLAS)
doc.core_properties.title='Permit requirements determination'
doc.core_properties.subject='Source linked project permit obligations and determination'
doc.core_properties.author='Reducto'
doc.core_properties.keywords='NextEra; permits; obligations; demonstration'
path=BASE/'NextEra_Permit_Determination_Template.docx';doc.save(path)
print(path)
# Build a source lookup from the already verified official-source catalogs.
catalog={}
for path in [ACCOUNT/'sources/public-permits/wheatridge-iii/source-registry.json',ACCOUNT/'sources/public-permits/multi-project/source-register.json']:
 for s in json.loads(path.read_text()):
  name=s.get('name') or s.get('file') or Path(s.get('local_path','')).name
  if not name:continue
  if name in catalog:continue
  catalog[name]={'title':s['title'],'issuer':s['issuer'],'date':s.get('date') or s.get('date_evidence'),'status':s['status'],'url':s.get('url') or s.get('direct_url'),'coverage':s.get('atlas_coverage') or s.get('role'),'project':s.get('project'),'holder':s.get('holder'),'developer':s.get('developer')}
aliases={
 'final-order-decision-excerpt-original-pages-1-126-128.pdf':('2026-06-26-WREFIIIAMD1-Final-Order.pdf','Supplied pages 1, 2, 3, 4 map to original pages 1, 126, 127, 128 of 934.'),
 'odfw-comment-letter-original-pages-521-522.pdf':('2026-06-26-WREFIIIAMD1-Final-Order.pdf','ODFW comment letter at original final-order pages 521-522; supplied two-page letter is correspondence, not a final permit condition.'),
 'proposed-order-cover-excerpt-original-pages-1-8.pdf':('2026-02-27-WREFIII-RFA1-Proposed-Order.pdf','Supplied original pages 1-8 of the 407-page proposed order; not a final approval.'),
 'wagon-trail-battery-determination-original-pages-1-7.pdf':('2024-11-22-WTS-ODOE-Determination-on-Wagon-Trail-Solar-ADR.pdf','Issued letter and agency evaluation, original pages 1-7 of 52; applicant/manufacturer attachments omitted.'),
 'sunstone-transfer-final-order-original-pages-1-13.pdf':('2026-06-26-SSPAMD1-Final-Order-on-AMD1.pdf','Original pages 1-13 of 54; duplicate certificate attachment omitted, with the complete amended certificate separately supplied.'),
 'boardman-hemingway-certificate-and-map-index-original-pages-1-81.pdf':('2024-08-23-B2HAMD2-Attachment-1-Second-Amended-Site-Certificate.pdf','Original pages 1-81 of 454, including certificate text, signatures and map index; detailed mapsets 82-454 omitted.')}
for alias,(original,coverage) in aliases.items():
 if original in catalog:catalog[alias]={**catalog[original],'coverage':coverage}
# Agency letter must carry its own status and title, not the parent order's.
if 'odfw-comment-letter-original-pages-521-522.pdf' in catalog:
 catalog['odfw-comment-letter-original-pages-521-522.pdf'].update({'title':'ODFW comments on proposed WREFIII Amendment 1 and WTSII Habitat Mitigation Plan','issuer':'Oregon Department of Fish and Wildlife','status':'Agency correspondence and recommendations; not final approval','date':'March 24, 2026' })
(BASE/'source-catalog-for-edit.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
print('Source catalog entries',len(catalog))
