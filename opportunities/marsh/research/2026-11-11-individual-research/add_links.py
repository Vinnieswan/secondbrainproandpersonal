import json,pathlib,zipfile,xml.etree.ElementTree as E
p=pathlib.Path('/tmp/marsh_individual_research_20261111');f=p/'marsh_50_researched.xlsx';links=json.loads((p/'native-links.json').read_text())
ns='http://schemas.openxmlformats.org/spreadsheetml/2006/main';rel='http://schemas.openxmlformats.org/officeDocument/2006/relationships';pr='http://schemas.openxmlformats.org/package/2006/relationships'
E.register_namespace('',ns);E.register_namespace('r',rel)
with zipfile.ZipFile(f) as z:files={n:z.read(n) for n in z.namelist()}
for sn,items in links.items():
 sp=f'xl/worksheets/sheet{sn}.xml';rp=f'xl/worksheets/_rels/sheet{sn}.xml.rels'
 root=E.fromstring(files[sp]);rels=E.fromstring(files[rp]) if rp in files else E.Element('{'+pr+'}Relationships');h=E.Element('{'+ns+'}hyperlinks')
 for i,(cell,url) in enumerate(items):
  rid='rIdEvidence'+str(i+1);E.SubElement(h,'{'+ns+'}hyperlink',{'ref':cell,'{'+rel+'}id':rid});E.SubElement(rels,'{'+pr+'}Relationship',{'Id':rid,'Type':rel+'/hyperlink','Target':url,'TargetMode':'External'})
 following={'printOptions','pageMargins','pageSetup','headerFooter','rowBreaks','colBreaks','customProperties','cellWatches','ignoredErrors','smartTags','drawing','legacyDrawing','legacyDrawingHF','picture','oleObjects','controls','webPublishItems','tableParts','extLst'}
 at=next((i for i,c in enumerate(root) if c.tag.split('}')[-1] in following),len(root));root.insert(at,h)
 # Preserve both frozen names/title and header in the exported native workbook.
 pane=root.find('.//{'+ns+'}pane')
 if pane is not None:pane.attrib.update({'xSplit':'3','ySplit':'5','topLeftCell':'D6','state':'frozen','activePane':'bottomRight'})
 files[sp]=E.tostring(root,encoding='utf-8',xml_declaration=True);files[rp]=E.tostring(rels,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(f.with_suffix('.tmp.xlsx'),'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in files.items():z.writestr(n,b)
f.with_suffix('.tmp.xlsx').replace(f)
print('Added',sum(len(v) for v in links.values()),'native hyperlinks.')
