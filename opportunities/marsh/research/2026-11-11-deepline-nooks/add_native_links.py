import json,pathlib,zipfile,xml.etree.ElementTree as E
p=pathlib.Path('/tmp/reducto_marsh_deepline_20261111')
m=json.loads((p/'master.json').read_text())
f=p/'marsh_50_prospecting.xlsx'
ns='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
rel='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
pr='http://schemas.openxmlformats.org/package/2006/relationships'
E.register_namespace('',ns);E.register_namespace('r',rel)
links={1:[('B'+str(i+6),r['linkedin_url']) for i,r in enumerate(m['selected'])]+[('I'+str(i+6),r['source_url']) for i,r in enumerate(m['selected']) if r.get('source_url')],2:[('C22','https://reducto.ai/blog/reducto-elysian-case-study')]}
with zipfile.ZipFile(f) as z:files={n:z.read(n) for n in z.namelist()}
for sn,items in links.items():
 sp=f'xl/worksheets/sheet{sn}.xml';rp=f'xl/worksheets/_rels/sheet{sn}.xml.rels'
 root=E.fromstring(files[sp]);rels=E.fromstring(files[rp]) if rp in files else E.Element('{'+pr+'}Relationships')
 h=E.Element('{'+ns+'}hyperlinks')
 for i,(cell,url) in enumerate(items):
  rid='rIdNativeLink'+str(i+1)
  E.SubElement(h,'{'+ns+'}hyperlink',{'ref':cell,'{'+rel+'}id':rid})
  E.SubElement(rels,'{'+pr+'}Relationship',{'Id':rid,'Type':rel+'/hyperlink','Target':url,'TargetMode':'External'})
 # OOXML hyperlinks follows validations/conditional formatting and precedes print settings.
 following={'printOptions','pageMargins','pageSetup','headerFooter','rowBreaks','colBreaks','customProperties','cellWatches','ignoredErrors','smartTags','drawing','legacyDrawing','legacyDrawingHF','picture','oleObjects','controls','webPublishItems','tableParts','extLst'}
 at=next((i for i,c in enumerate(root) if c.tag.split('}')[-1] in following),len(root))
 root.insert(at,h);files[sp]=E.tostring(root,encoding='utf-8',xml_declaration=True);files[rp]=E.tostring(rels,encoding='utf-8',xml_declaration=True)
temp=f.with_suffix('.tmp.xlsx')
with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in files.items():z.writestr(n,b)
temp.replace(f)
with zipfile.ZipFile(f) as z:
 count=sum(len(E.fromstring(z.read(f'xl/worksheets/sheet{n}.xml')).findall('.//{'+ns+'}hyperlink')) for n in links)
 assert count==sum(map(len,links.values()))
 assert b'HYPERLINK is not implemented' not in b''.join(z.read(n) for n in z.namelist() if n.endswith('.xml'))
print('Verified native hyperlinks:',count)

