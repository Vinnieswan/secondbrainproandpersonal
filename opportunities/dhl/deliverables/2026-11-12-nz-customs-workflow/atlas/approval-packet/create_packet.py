from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import json, hashlib, re
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from pypdf import PdfReader, PdfWriter

ROOT=Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/dhl/deliverables/2026-11-12-nz-customs-workflow/atlas/approval-packet')
OUT=ROOT/'output/pdf'; OUT.mkdir(parents=True,exist_ok=True)
W,H=A4; M=38; CW=W-2*M
INK=HexColor('#182C3A'); BLUE=HexColor('#173E57'); MUTED=HexColor('#596873'); LINE=HexColor('#C9D2D9'); PALE=HexColor('#F1F5F7')
SID='SHP-LAXAKL-0842'; INV='PL-261110-0842'; PL='PL-PK-261110-0842'; AWB='MKA-LAXAKL-0842'; PO='KH-PO-3100'
SELLER='Pacific Loom Apparel LLC'; BUYER='Kestrel Harbour Outfitters Ltd'
SELL=SELLER+'<br/>110 Harbor Commerce Avenue<br/>Los Angeles, CA 90012<br/>UNITED STATES<br/>orders@pacificloom.example'
BUY=BUYER+'<br/>23 Seabright Way<br/>Auckland 1010<br/>NEW ZEALAND<br/>purchasing@kestrelharbour.example'
ITEMS=[
 {'sku':'PL-CT-NV-M','color':'Navy','size':'M','chest_cm':104,'qty':100,'cartons':5,'range':'01-05','net':25,'gross':30},
 {'sku':'PL-CT-WH-L','color':'White','size':'L','chest_cm':112,'qty':80,'cartons':4,'range':'06-09','net':20,'gross':24},
 {'sku':'PL-CT-CH-XL','color':'Charcoal','size':'XL','chest_cm':120,'qty':120,'cartons':6,'range':'10-15','net':30,'gross':36}
]
def money(x): return f'{Decimal(str(x)):,.2f}'
def para(c,text,x,top,width,size=9.4,leading=None,color=INK,bold=False):
 style=ParagraphStyle('p',fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,leading=leading or size*1.28,textColor=color,spaceAfter=0)
 p=Paragraph(text,style);_,h=p.wrap(width,H);p.drawOn(c,x,top-h);return h
def box(c,x,top,width,height,label,text,size=9.4):
 c.setStrokeColor(LINE);c.setLineWidth(.6);c.rect(x,top-height,width,height,fill=0)
 para(c,label.upper(),x+10,top-9,width-20,7.5,10,MUTED,True)
 para(c,text,x+10,top-26,width-20,size)
def header(c,brand,sub,title,number):
 c.setFillColor(BLUE);c.rect(0,H-7,W,7,stroke=0,fill=1)
 para(c,brand,M,H-35,268,20,23,BLUE,True)
 para(c,sub,M,H-61,270,9,12,MUTED)
 c.setFillColor(INK);c.setFont('Helvetica-Bold',15);c.drawRightString(W-M,H-46,title)
 c.setFont('Helvetica',11);c.drawRightString(W-M,H-66,number)
 c.setStrokeColor(BLUE);c.setLineWidth(1.2);c.line(M,H-86,W-M,H-86)
def strip(c,entries,top=H-100,height=43):
 widths=[CW/len(entries)]*len(entries);x=M
 for label,value in entries:
  c.setFillColor(PALE);c.rect(x,top-height,CW/len(entries),height,stroke=0,fill=1)
  para(c,label.upper(),x+8,top-7,CW/len(entries)-16,7.2,9,MUTED,True)
  para(c,escape(str(value)),x+8,top-22,CW/len(entries)-16,9.1,11,INK,True)
  x+=CW/len(entries)
def parties(c,top=H-155):
 bw=(CW-12)/2
 box(c,M,top,bw,100,'Shipper / Exporter',SELL)
 box(c,M+bw+12,top,bw,100,'Consignee / Importer',BUY)
def table(c,data,widths,top,row_heights=None,font=9):
 style=ParagraphStyle('cell',fontName='Helvetica',fontSize=font,leading=font*1.2,textColor=INK)
 wrapped=[]
 for i,row in enumerate(data):
  wrapped.append([Paragraph(str(v),ParagraphStyle('h',parent=style,fontName='Helvetica-Bold',textColor=white,fontSize=8,leading=10)) if i==0 else Paragraph(str(v),style) for v in row])
 t=Table(wrapped,colWidths=widths,rowHeights=row_heights)
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),BLUE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,0),.8,BLUE),('GRID',(0,1),(-1,-1),.4,LINE),('ROWBACKGROUNDS',(0,1),(-1,-1),[white,PALE])]))
 _,h=t.wrap(CW,H);t.drawOn(c,M,top-h);return h
def footer(c,kind):
 c.setStrokeColor(LINE);c.line(M,48,W-M,48)
 para(c,kind+'  |  '+SID,M,38,CW-70,7.2,9,MUTED)
 c.setFont('Helvetica',7.2);c.setFillColor(MUTED);c.drawRightString(W-M,30,'Page 1 of 1')
def start(name,title):
 c=canvas.Canvas(str(OUT/name),pagesize=A4);c.setTitle(title);c.setAuthor('Document Preparation');return c
def invoice():
 name='Commercial-Invoice-PL-261110.pdf';c=start(name,'Commercial Invoice '+INV)
 header(c,'PACIFIC LOOM','APPAREL LLC','COMMERCIAL INVOICE',INV)
 strip(c,[('Shipment reference',SID),('Invoice date','10 November 2026'),('Purchase order',PO)])
 parties(c)
 strip(c,[('Transport mode','AIR'),('Port of loading','LOS ANGELES'),('Destination port','AUCKLAND')],top=H-269,height=45)
 rows=[['SKU','Description of goods','Qty','Unit','Unit price<br/>NZD / PCS','Amount<br/>NZD']]
 for x in ITEMS:
  desc='Men\'s knitted cotton T-shirt<br/>100% cotton; '+x['color']+'; size '+x['size']+'<br/>Chest '+str(x['chest_cm'])+' cm; origin US'
  rows.append([x['sku'],desc,str(x['qty']),'PCS',money(20),money(x['qty']*20)])
 table(c,rows,[81,179,34,33,87,CW-414],top=H-330,row_heights=[32,51,51,51],font=8.6)
 box(c,M,H-530,285,115,'Commercial terms','FCA LOS ANGELES (Incoterms 2020). Net 30.<br/>Packaging is included in the goods price. International freight and insurance are excluded from the invoice total.<br/>Freight NZD 900.00 and insurance NZD 60.00 are billed separately under '+AWB+'.',9)
 x=M+297
 c.setFillColor(PALE);c.rect(x,H-606,CW-297,76,stroke=0,fill=1)
 para(c,'INVOICE TOTAL',x+12,H-541,CW-321,8.5,11,MUTED,True)
 para(c,'NZD '+money(6000),x+12,H-560,CW-321,22,26,BLUE,True)
 para(c,'Goods only - 300 PCS',x+12,H-591,CW-321,8.5,11,MUTED)
 para(c,'Shipment totals: 15 cartons | Net 75.00 KG | Gross 90.00 KG',x,H-619,CW-297,8.8,12)
 box(c,M,H-660,CW,108,'Origin and valuation statement','Country of origin of all goods: UNITED STATES. Plain, new, short-sleeve crewneck T-shirts, without fasteners; adult sizes exceeding 81 cm chest measurement.<br/>Buyer and seller are unrelated. No assists, royalties, resale proceeds, rebates or other price adjustments apply. Packing is included. International freight and insurance are excluded from the goods value.<br/>Issued electronically by '+SELLER+'.',8.8)
 footer(c,'Commercial Invoice '+INV);c.save();return name
def packing():
 name='Packing-List-PL-261110.pdf';c=start(name,'Packing List '+PL)
 header(c,'PACIFIC LOOM','APPAREL LLC','PACKING LIST',PL)
 strip(c,[('Shipment reference',SID),('Invoice reference',INV),('Packing date','10 November 2026')])
 parties(c)
 strip(c,[('Transport mode','AIR'),('Port of loading','LOS ANGELES'),('Destination port','AUCKLAND')],top=H-269,height=45)
 rows=[['Cartons','SKU','Description','Quantity<br/>PCS','Net wt.<br/>KG','Gross wt.<br/>KG']]
 for x in ITEMS: rows.append([x['range'],x['sku'],'Knitted cotton T-shirts<br/>'+x['color']+' / '+x['size'],str(x['qty']),money(x['net']),money(x['gross'])])
 table(c,rows,[61,87,159,64,73,CW-444],top=H-330,row_heights=[32,46,46,46],font=9)
 strip(c,[('Total cartons','15'),('Total quantity','300 PCS'),('Net weight','75.00 KG'),('Gross weight','90.00 KG')],top=H-515,height=50)
 box(c,M,H-584,CW,111,'Packaging and shipping marks','15 corrugated cartons; 20 pieces per carton. Each carton measures 50 x 40 x 30 cm. Total volume: 0.90 CBM.<br/>Carton shipping mark: '+SID+'; cartons 01/15 through 15/15.<br/>Cartons 01-05: Navy M. Cartons 06-09: White L. Cartons 10-15: Charcoal XL.<br/>New corrugated packaging. No wooden pallets or dunnage.',9.2)
 box(c,M,H-709,CW,59,'Transport reference','Air waybill '+AWB+'. Goods quantity is 300 individual pieces (PCS); 15 is the carton count.',9.2)
 footer(c,'Packing List '+PL);c.save();return name
def waybill():
 name='Air-Waybill-MKA-261111.pdf';c=start(name,'Air Waybill '+AWB)
 header(c,'MERIDIAN KESTREL','AIRFREIGHT','AIR WAYBILL',AWB)
 strip(c,[('Shipment reference',SID),('Waybill issue date','11 November 2026'),('Invoice reference',INV)])
 parties(c)
 strip(c,[('Transport mode','AIR'),('Airport of departure','LOS ANGELES'),('Airport of destination','AUCKLAND')],top=H-269,height=45)
 box(c,M,H-331,CW,72,'Routing and handling','Routing: direct air service, LOS ANGELES to AUCKLAND. Scheduled arrival: 12 November 2026.<br/>Merchandise: new 100% cotton knitted T-shirts. Keep cartons dry. No dangerous goods declared.',9.6)
 strip(c,[('Packages','15 cartons'),('Goods quantity','300 PCS'),('Net cargo weight','75.00 KG'),('Gross cargo weight','90.00 KG')],top=H-419,height=50)
 rows=[['Charge description','Basis','Currency','Amount']]
 rows += [['International air freight','150.00 chargeable KG x 6.00','NZD','900.00'],['Cargo insurance premium','Goods value 6,000.00','NZD','60.00'],['TOTAL FREIGHT AND INSURANCE','Prepaid','NZD','960.00']]
 table(c,rows,[203,161,52,CW-416],top=H-491,row_heights=[27,38,38,34],font=9.2)
 box(c,M,H-648,CW,95,'Cargo and declared values','Total volume: 0.90 CBM. Chargeable weight: 150.00 KG. Actual gross cargo weight: 90.00 KG.<br/>Declared goods value: NZD 6,000.00, excluding international freight and insurance. Country of origin: UNITED STATES.<br/>Carriage reference: '+AWB+'. Issued electronically by Meridian Kestrel Airfreight.',9.1)
 footer(c,'Air Waybill '+AWB);c.save();return name
def worksheet():
 name='Preparation-Worksheet-KH-261112.pdf';c=start(name,'Entry Preparation Worksheet KH-261112-0842')
 header(c,'KESTREL HARBOUR','OUTFITTERS LTD','PREPARATION WORKSHEET','KH-261112-0842')
 strip(c,[('Shipment reference',SID),('Assessment date','12 November 2026'),('Currency / mode','NZD / AIR')])
 box(c,M,H-159,CW,89,'Classification and source reconciliation','Invoice '+INV+', packing list '+PL+' and air waybill '+AWB+' reconcile to 300 PCS in 15 cartons; net 75.00 KG and gross 90.00 KG.<br/>100% cotton knitted T-shirts, adult chest measurements 104-120 cm. NZ tariff 6109.10.12, statistical key 00F; normal rate 10%. Origin UNITED STATES; no preference claimed.',9.4)
 rows=[['Assessment component','Basis / calculation','NZD']]
 rows += [
 ['Customs value - goods','Invoice total; packaging included','6,000.00'],
 ['International freight','Separately billed; not in goods value','900.00'],
 ['International insurance','Separately billed; not in goods value','60.00'],
 ['Import duty','6,000.00 x 10%','600.00'],
 ['Import GST','(6,000.00 + 600.00 + 900.00 + 60.00) x 15%','1,134.00'],
 ['Customs air levy','7.24 + GST 1.09','8.33'],
 ['MPI goods levy','44.57 + GST 6.69','51.26'],
 ['STATUTORY CHARGES SUBTOTAL','Duty + import GST + levies including GST','1,793.59']]
 table(c,rows,[185,245,CW-430],top=H-268,row_heights=[27,31,31,31,31,37,31,31,35],font=9)
 box(c,M,H-579,CW,105,'Preparation review','One consignment under a single waybill; no other supplier consignments are aggregated. Goods value excludes international freight and insurance. Seller and buyer are unrelated; no assists, royalties or other valuation adjustments.<br/>New manufactured apparel in corrugated cartons; no food, plant goods, animal goods, excise goods, wood packaging or dangerous goods. Quantity, package, route, party and weight checks complete.<br/>Preparation status: READY FOR FINAL REVIEW.',9.1)
 para(c,'Statutory charges exclude brokerage, disbursement, storage, delivery and other commercial service fees. This worksheet does not establish full landed cost or government release.',M,H-699,CW,8.5,11,MUTED)
 para(c,'References checked 12 November 2026: <link href="https://www.customs.govt.nz/media/rxuexxcm/section-xi-effective-20-october-2026.pdf#page=98" color="#173E57">NZ Working Tariff</link> | <link href="https://www.customs.govt.nz/business/goods-levies" color="#173E57">Goods levies</link> | <link href="https://www.customs.govt.nz/sending-and-receiving/duty-and-gst/duty-and-allowances" color="#173E57">Duty and GST</link>.',M,H-735,CW,8,10,MUTED)
 footer(c,'Preparation Worksheet KH-261112-0842');c.save();return name

files=[invoice(),packing(),waybill(),worksheet()]
writer=PdfWriter()
for f in files:
 for page in PdfReader(OUT/f).pages:writer.add_page(page)
writer.add_metadata({'/Title':'Shipment Documentation Packet - '+SID,'/Author':'Document Preparation'})
packet=OUT/'Shipment-Documentation-Packet.pdf'
with packet.open('wb') as f:writer.write(f)
for f in files+[packet.name]:
 r=PdfReader(OUT/f);text='\n'.join(p.extract_text() or '' for p in r.pages)
 assert not re.search(r'synthetic|demonstration|specimen|\bdemo\b|watermark',text,re.I),f
 assert SID in text
checks={'invoice_total':6000,'quantity_pcs':300,'cartons':15,'net_kg':75,'gross_kg':90,'freight_nzd':900,'insurance_nzd':60,'duty_nzd':'600.00','import_gst_nzd':'1134.00','levies_including_gst_nzd':'59.59','statutory_total_nzd':'1793.59'}
assert sum(x['qty'] for x in ITEMS)==300 and sum(x['cartons'] for x in ITEMS)==15
assert sum(x['net'] for x in ITEMS)==75 and sum(x['gross'] for x in ITEMS)==90
assert sum(x['qty']*20 for x in ITEMS)==6000
manifest={'case':'A01','shipment_reference':SID,'invoice':INV,'packing_list':PL,'waybill':AWB,'provenance':'Authored synthetic test fixture requested by the user; document pages intentionally unmarked. Fictional parties and transaction. Not genuine shipment evidence.','visible_document_markings':False,'expected':checks,'items':ITEMS,'files':[]}
for f in files+[packet.name]:
 path=OUT/f;manifest['files'].append({'file':f,'path':str(path),'size':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'pages':len(PdfReader(path).pages)})
(ROOT/'fixture-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'files':manifest['files'],'arithmetic':checks,'unmarked_document_text_check':True}))
