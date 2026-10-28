import json,math
from pathlib import Path
from openpyxl import load_workbook
from PIL import ImageFont
from artifact_tool_v2 import SpreadsheetFile,Blob
root=Path('/workspace/reducto-sales-project')
patch=json.loads((root/'research/fm-financial-ai-patch-2026-10-26.json').read_text())
source=Path('/workspace/attachments/b5570d4a-7a78-4eed-8d13-59a9dc662559/Vinnie Vaswani — Atlas ABM Account Plans.xlsx')
w=load_workbook(source);s=w['FM']
font=ImageFont.truetype('/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf',14)
def col_width(c):
 for dim in s.column_dimensions.values():
  if dim.min<=c<=dim.max:return dim.width*7+5
 return 64
width=sum(col_width(c) for c in range(2,11))-16
requests=[];report=[]
for item in patch['cells']:
 s[item['cell']]=item['text'];r=item['row'];lines=0
 for para in item['text'].split('\n'):
  line=''
  for word in para.split():
   nxt=(line+' '+word).strip()
   if font.getlength(nxt)>width and line:lines+=1;line=word
   else:line=nxt
  lines+=1
 old_total=sum((s.row_dimensions[x].height or 15)*4/3 for x in [r,r+1])
 need=max(old_total,math.ceil(lines*18+20))
 each=math.ceil(need/2)
 for x in [r,r+1]:
  s.row_dimensions[x].height=each*.75
 requests.append({'updateDimensionProperties':{'range':{'sheetId':200001,'dimension':'ROWS','startIndex':r-1,'endIndex':r+1},'properties':{'pixelSize':each},'fields':'pixelSize'}})
 report.append({'cell':item['cell'],'lines':lines,'width_px':round(width),'before_total_px':old_total,'after_total_px':each*2})
p=root/'research/fm-financial-ai-preview.xlsx';w.save(p)
(root/'research/fm-financial-ai-dimensions.json').write_text(json.dumps({'requests':requests,'report':report},indent=2))
print(json.dumps(report))
a=SpreadsheetFile.import_xlsx(Blob.load(p))
out=a.render({'sheet_name':'FM','range':'A9:J16','scale':1.5})
print(type(out),list(out.keys()) if isinstance(out,dict) else '')
# The Python rendering adapter returns a blob-like object.
if hasattr(out,'save'):out.save(root/'research/fm-financial-ai-preview.png')
elif isinstance(out,dict):
 import base64
 if 'data' in out:(root/'research/fm-financial-ai-preview.png').write_bytes(base64.b64decode(out['data']))
 else:print(str(out)[:800])
