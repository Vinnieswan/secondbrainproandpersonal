import json,math
from pathlib import Path
from openpyxl import load_workbook
from PIL import ImageFont
from artifact_tool_v2 import SpreadsheetFile,Blob
root=Path('/workspace/reducto-sales-project')
p=json.loads((root/'research/fm-contacts-import-patch-2026-10-26.json').read_text())
source=Path('/workspace/attachments/571db44f-2475-4a9a-8347-ba62d016bdbd/Vinnie Vaswani — Atlas ABM Account Plans.xlsx')
w=load_workbook(source);s=w['FM']
font=ImageFont.truetype('/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf',14)
def width(col):
 for d in s.column_dimensions.values():
  if d.min<=col<=d.max:return d.width*7+5
 return 64
for c in p['cells']:
 if 'userEnteredValue' in c['data']:s[c['cell']]=c['data']['userEnteredValue']['stringValue']
 if c['col']==3:s[c['cell']].hyperlink=c['data']['userEnteredValue']['stringValue']
def lines(text,w):
 total=0
 for para in str(text or '').split('\n'):
  line=''
  for word in para.split():
   if font.getlength((line+' '+word).strip())<=w:line=(line+' '+word).strip();continue
   if line:total+=1;line=''
   for char in word:
    if font.getlength(line+char)>w:total+=1;line=''
    line+=char
  total+=1
 return total
requests=[];report=[]
for r in range(28,41):
 old=(s.row_dimensions[r].height or 15)*4/3
 need=math.ceil(max(lines(s.cell(r,c).value,width(c)-12)*17+14 for c in range(2,11)))
 if need>old:
  requests.append({'updateDimensionProperties':{'range':{'sheetId':200001,'dimension':'ROWS','startIndex':r-1,'endIndex':r},'properties':{'pixelSize':need},'fields':'pixelSize'}})
  s.row_dimensions[r].height=need*.75
  report.append({'row':r,'before_px':old,'after_px':need})
(root/'research/fm-contacts-dimensions-2026-10-26.json').write_text(json.dumps({'requests':requests,'report':report},indent=2))
preview=root/'research/fm-contacts-preview-2026-10-26.xlsx';w.save(preview)
print(json.dumps(report))
a=SpreadsheetFile.import_xlsx(Blob.load(preview))
a.render({'sheet_name':'FM','range':'B27:J31','scale':1.5}).save(root/'research/fm-contacts-preview-2026-10-26.png')
print('Preview ready')
