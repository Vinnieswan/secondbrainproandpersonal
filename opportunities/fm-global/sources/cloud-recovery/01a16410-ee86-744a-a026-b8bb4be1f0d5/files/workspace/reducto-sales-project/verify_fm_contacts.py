import json,shutil
from pathlib import Path
from openpyxl import load_workbook
from artifact_tool_v2 import SpreadsheetFile,Blob
root=Path('/workspace/reducto-sales-project')
before=Path('/workspace/attachments/571db44f-2475-4a9a-8347-ba62d016bdbd/Vinnie Vaswani — Atlas ABM Account Plans.xlsx')
after=Path('/workspace/attachments/5f0ec283-a88e-4828-b4a5-39ca0622d7a9/Vinnie Vaswani — Atlas ABM Account Plans.xlsx')
a=load_workbook(before);b=load_workbook(after)
changes=[];unexpected=[];dimensions=[]
expected_dims={x['row']:x['after_px']*.75 for x in json.loads((root/'research/fm-contacts-dimensions-2026-10-26.json').read_text())['report']}
for title in a.sheetnames:
 s=a[title];t=b[title]
 if set(map(str,s.merged_cells.ranges))!=set(map(str,t.merged_cells.ranges)):unexpected.append(title+' merges')
 for row in s:
  for old in row:
   new=t[old.coordinate]
   fields=[]
   if old.value!=new.value:fields.append('value')
   if (old.comment.text if old.comment else None)!=(new.comment.text if new.comment else None):fields.append('note')
   if old._style!=new._style:fields.append('style')
   if str(old.hyperlink)!=str(new.hyperlink):fields.append('hyperlink')
   for f in fields:
    c={'sheet':title,'cell':old.coordinate,'field':f};changes.append(c)
    allowed=title=='FM' and 28<=old.row<=40 and ((old.column==2 and f=='note') or (old.column==3) or (old.column==4 and f in ['value','note']) or (old.column==10))
    if not allowed:unexpected.append(c)
 for k in set(s.row_dimensions)|set(t.row_dimensions):
  if s.row_dimensions[k].height!=t.row_dimensions[k].height:
   d={'sheet':title,'row':k,'before_pt':s.row_dimensions[k].height,'after_pt':t.row_dimensions[k].height};dimensions.append(d)
   if title!='FM' or t.row_dimensions[k].height!=expected_dims.get(k):unexpected.append(d)
 for k in set(s.column_dimensions)|set(t.column_dimensions):
  if s.column_dimensions[k].width!=t.column_dimensions[k].width:unexpected.append(title+' column '+k+' width')
 if str(s.data_validations)!=str(t.data_validations):unexpected.append(title+' validations')
report={'changes':changes,'dimensions':dimensions,'unexpected':unexpected}
(root/'research/fm-contacts-verification-2026-10-26.json').write_text(json.dumps(report,indent=2))
print(json.dumps({'changed_fields':len(changes),'changed_rows':len(dimensions),'unexpected':unexpected}))
assert not unexpected,unexpected
saved=root/'research/fm-contacts-final-2026-10-26.xlsx';shutil.copyfile(after,saved)
w=SpreadsheetFile.import_xlsx(Blob.load(saved))
for i,r in enumerate(['B27:J31','B32:J36','B37:J41'],1):
 w.render({'sheet_name':'FM','range':r,'scale':1.5}).save(root/f'research/fm-contacts-final-{i}-2026-10-26.png')
print('Final export comparison and three renders complete.')
