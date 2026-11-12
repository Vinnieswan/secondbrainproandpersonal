from pathlib import Path
import re, json, hashlib, xml.etree.ElementTree as ET
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from pypdf import PdfReader, PdfWriter

ROOT=Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/dhl/deliverables/2026-11-12-nz-customs-workflow/atlas/expansion')
ASSETS=ROOT/'assets'; ASSETS.mkdir(exist_ok=True)
DERIVED=ROOT/'prepared-sources'; DERIVED.mkdir(exist_ok=True)
splits=[
 ('S12-watersports-108098.pdf',[0],'S12-invoice-108098-source-p1.pdf','S12'),
 ('S12-watersports-108098.pdf',[1],'S12-packing-108098-source-p2.pdf','S12'),
 ('S13-eyewear-packing-IF159035.pdf',[0],'S13-packing-IF159035-source-p1.pdf','S13')
]
manifest=[]
for original,pages,name,case in splits:
 source=ROOT/'originals'/original; reader=PdfReader(source); writer=PdfWriter()
 for page in pages: writer.add_page(reader.pages[page])
 target=DERIVED/name
 with target.open('wb') as handle: writer.write(handle)
 manifest.append({'case':case,'file':name,'path':str(target),'source_file':original,'source_pages':[p+1 for p in pages],'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'size':target.stat().st_size,'pageCount':len(pages),'transformation':'Lossless page selection. Original complete downloaded PDF retained.'})
(ROOT/'derived-source-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')

DHL_RED=HexColor('#D40511'); YELLOW=HexColor('#FFCC00'); INK=HexColor('#222222'); MUTED=HexColor('#555555')
W,H=A4
svg=ET.parse(ROOT/'dhl-logo.svg').getroot()
paths=[e.attrib['d'] for e in svg.iter() if e.tag.endswith('path')]
def draw_logo(c,x,y,width):
 c.saveState(); c.translate(x,y+width*20/143.5);c.scale(width/143.5,-width/143.5);c.setFillColor(DHL_RED)
 for d in paths:
  tokens=re.findall(r'[A-Za-z]|[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?',d)
  i=0;cmd=None;cx=cy=sx=sy=0;last_control=None;pen=c.beginPath()
  while i<len(tokens):
   if re.fullmatch('[A-Za-z]',tokens[i]):cmd=tokens[i];i+=1
   op=cmd.lower();relative=cmd.islower()
   if op=='z':pen.close();cx,cy=sx,sy;cmd=None;last_control=None;continue
   count={'m':2,'l':2,'h':1,'v':1,'c':6,'s':4}.get(op)
   if count is None:raise ValueError('Unsupported SVG command '+str(cmd))
   a=list(map(float,tokens[i:i+count]));i+=count
   if op in ('m','l'):
    nx=a[0]+(cx if relative else 0);ny=a[1]+(cy if relative else 0)
    if op=='m':pen.moveTo(nx,ny);sx,sy=nx,ny;cmd='l' if relative else 'L'
    else:pen.lineTo(nx,ny)
    cx,cy=nx,ny;last_control=None
   elif op=='h':cx=a[0]+(cx if relative else 0);pen.lineTo(cx,cy);last_control=None
   elif op=='v':cy=a[0]+(cy if relative else 0);pen.lineTo(cx,cy);last_control=None
   elif op=='c':
    ox,oy=(cx,cy) if relative else (0,0)
    x1,y1,x2,y2,nx,ny=a[0]+ox,a[1]+oy,a[2]+ox,a[3]+oy,a[4]+ox,a[5]+oy
    pen.curveTo(x1,y1,x2,y2,nx,ny);cx,cy=nx,ny;last_control=(x2,y2)
   elif op=='s':
    ox,oy=(cx,cy) if relative else (0,0)
    x1,y1=(2*cx-last_control[0],2*cy-last_control[1]) if last_control else (cx,cy)
    x2,y2,nx,ny=a[0]+ox,a[1]+oy,a[2]+ox,a[3]+oy
    pen.curveTo(x1,y1,x2,y2,nx,ny);cx,cy=nx,ny;last_control=(x2,y2)
  c.drawPath(pen,stroke=0,fill=1)
 c.restoreState()

target=ASSETS/'DHL-Customs-Preparation-Review-Template.pdf'
c=canvas.Canvas(str(target),pagesize=A4)
c.setTitle('DHL Global Forwarding - Customs preparation review')
c.setAuthor('DHL demo workspace')
def header(title,page):
 c.setFillColor(YELLOW);c.rect(0,H-50,W,50,fill=1,stroke=0)
 draw_logo(c,36,H-34,120)
 c.setFillColor(DHL_RED);c.setFont('Helvetica-Bold',10);c.drawRightString(W-36,H-28,'GLOBAL FORWARDING | REVIEW DESK')
 c.setFillColor(INK);c.setFont('Helvetica-Bold',21);c.drawString(36,H-80,title)
 if page==2:
  c.setFont('Helvetica',8);c.setFillColor(MUTED);c.drawString(36,H-96,'Internal demonstration | Source evidence retained | Preparation decision only')
 c.setStrokeColor(HexColor('#CCCCCC'));c.line(36,48,W-36,48)
 c.setFont('Helvetica',7);c.drawString(36,34,'A preparation decision is not a customs release. Original source routes and assumptions must remain visible.')
 c.drawRightString(W-36,22,str(page))
def field(name,label,x,y,w,h,size=10,multi=True,color=INK,font='Helvetica'):
 c.setFillColor(color);c.setFont('Helvetica-Bold',9);c.drawString(x,y+h+6,label)
 c.acroForm.textfield(name=name,tooltip=label,x=x,y=y,width=w,height=h,fontName=font,fontSize=size,
  fillColor=white,textColor=INK,borderColor=HexColor('#C6C6C6'),borderWidth=.6,borderStyle='solid',
  forceBorder=True,fieldFlags='multiline' if multi else 0,maxlen=30000,value='')
header('Customs preparation review',1)
field('case_reference','CASE / SOURCE REFERENCE',36,712,132,24,11,False)
field('final_disposition','PREPARATION DISPOSITION',188,706,371,34,18,False)
field('decision_headline','DECISION IN ONE SENTENCE',36,650,523,37,11)
field('shipment_summary','SHIPMENT AND DOCUMENT SNAPSHOT',36,552,523,73,10)
field('approved_summary','APPROVED FOR PREPARATION',36,460,523,61,9,color=HexColor('#17613B'))
field('held_summary','HELD FOR EVIDENCE',36,345,523,83,9,color=HexColor('#8A5700'))
field('rejected_summary','REJECTED FOR PREPARATION',36,254,523,61,9,color=DHL_RED)
field('next_action','NEXT ACTION / EVIDENCE OWNER',36,160,523,67,10)
field('charges_summary','CHARGE ASSESSMENT AND ASSUMPTIONS',36,72,523,61,9)
c.showPage()
header('Evidence and line-item decisions',2)
field('case_reference_repeat','CASE / DISPOSITION',36,710,523,22,10,False)
field('line_items','LINE-ITEM DECISIONS - USE OVERFLOW PAGES IF NEEDED',36,366,523,317,8.5,font='Courier')
field('evidence_requests','EVIDENCE REQUESTS / RESOLUTION CHECKLIST',36,201,523,137,9)
field('source_references','SOURCE DOCUMENTS AND PAGE REFERENCES',36,80,523,101,8.5)
c.setFillColor(MUTED);c.setFont('Helvetica',7);c.drawString(36,61,'Decision basis: dated rule snapshot plus deterministic checks and the configured agent policy.')
c.save()
reader=PdfReader(target);fields=reader.get_fields()
assert len(reader.pages)==2 and len(fields)==13,(len(reader.pages),len(fields))
print(json.dumps({'template':str(target),'pages':len(reader.pages),'canonical_fields':list(fields),'derived_sources':manifest},indent=2))
