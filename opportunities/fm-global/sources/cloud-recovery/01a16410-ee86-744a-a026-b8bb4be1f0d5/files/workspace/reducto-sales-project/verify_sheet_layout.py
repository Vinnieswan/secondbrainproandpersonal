import json,math
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter,coordinate_to_tuple
from PIL import ImageFont

root=Path('/workspace/reducto-sales-project')
source=Path('/workspace/attachments/41042bba-8cd0-43be-a178-68bd520447bc/Vinnie Vaswani — Atlas ABM Account Plans.xlsx')
w=load_workbook(source)
manifest=json.loads((root/'research/final-write-manifest.json').read_text())
ids={1643700800:0,200001:1,200002:2,200003:3,200004:4,200005:5}
rows={}
for u in manifest:
 r,c=coordinate_to_tuple(u['cell'])
 if 'userEnteredValue' in u and 28<=r<=42:rows[(u['sheetId'],r)]=u['sheet']
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
def lines(text,width):
 n=0
 for para in str(text or '').split('\n'):
  line=''
  for word in para.split():
   if font.getlength((line+' '+word).strip())<=width:line=(line+' '+word).strip();continue
   if line:n+=1;line=''
   for ch in word:
    if font.getlength(line+ch)>width:n+=1;line=''
    line+=ch
  n+=1
 return n
requests=[];report=[]
for (sid,r),title in rows.items():
 s=w.worksheets[ids[sid]]
 def width(c):
  for dim in s.column_dimensions.values():
   if dim.min<=c<=dim.max:return dim.width*7+5
  return (s.sheet_format.defaultColWidth or 12.63)*7+5
 need=math.ceil(max(lines(s.cell(r,c).value,width(c)-12)*16+16 for c in range(2,11)))
 old=(s.row_dimensions[r].height or 21)*4/3
 if need>old:
  requests.append({'updateDimensionProperties':{'range':{'sheetId':sid,'dimension':'ROWS','startIndex':r-1,'endIndex':r},'properties':{'pixelSize':need},'fields':'pixelSize'}})
  s.row_dimensions[r].height=need*.75
  report.append({'sheet':title,'row':r,'before_px':old,'after_px':need})
(root/'research/final-format-requests.json').write_text(json.dumps(requests))
(root/'research/final-format-report.json').write_text(json.dumps(report,indent=2))
w.save(root/'research/final-layout-preview.xlsx')
print(json.dumps(report))
