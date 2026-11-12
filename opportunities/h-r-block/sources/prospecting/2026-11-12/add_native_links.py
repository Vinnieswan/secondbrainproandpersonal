# Artifact Tool does not calculate HYPERLINK. Add native OOXML links to its static export.
from pathlib import Path
import json, zipfile, xml.etree.ElementTree as ET
BASE=Path('/private/tmp/reducto_hrblock_20261112')
FILE=Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/h-r-block/outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/hrblock-50-contacts.xlsx')
MAIN='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG='http://schemas.openxmlformats.org/package/2006/relationships'
ET.register_namespace('',MAIN);ET.register_namespace('r',REL)
links=json.loads((BASE/'native-links.json').read_text())
with zipfile.ZipFile(FILE) as z:parts={name:z.read(name) for name in z.namelist()}
for n,sheetname in enumerate(['Contacts','Research'],1):
    sheetpath=f'xl/worksheets/sheet{n}.xml';relpath=f'xl/worksheets/_rels/sheet{n}.xml.rels'
    sheet=ET.fromstring(parts[sheetpath]);rels=ET.fromstring(parts[relpath]) if relpath in parts else ET.Element('{'+PKG+'}Relationships')
    group=ET.Element('{'+MAIN+'}hyperlinks')
    for i,link in enumerate(links[sheetname],1):
        rid=f'rIdEvidence{i}'
        ET.SubElement(rels,'{'+PKG+'}Relationship',{'Id':rid,'Type':REL+'/hyperlink','Target':link['url'],'TargetMode':'External'})
        ET.SubElement(group,'{'+MAIN+'}hyperlink',{'ref':link['cell'],'{'+REL+'}id':rid})
    following={'printOptions','pageMargins','pageSetup','headerFooter','rowBreaks','colBreaks','customProperties','cellWatches','ignoredErrors','smartTags','drawing','legacyDrawing','legacyDrawingHF','picture','oleObjects','controls','webPublishItems','tableParts','extLst'}
    insert=next((i for i,x in enumerate(list(sheet)) if x.tag.split('}')[-1] in following),len(sheet))
    sheet.insert(insert,group)
    parts[sheetpath]=ET.tostring(sheet,encoding='utf-8',xml_declaration=True)
    parts[relpath]=ET.tostring(rels,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(FILE,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for name,content in parts.items():z.writestr(name,content)
print('Native clickable links:',sum(map(len,links.values())))
