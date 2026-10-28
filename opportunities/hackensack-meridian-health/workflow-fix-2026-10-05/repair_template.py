from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
import hashlib, json

HERE = Path(__file__).resolve().parent
SOURCE = Path('/Users/vinniesfolder/Downloads/Cycle 1, Day 1 Phase 1a BG-C0979-101  (1).docx')
OUT = HERE / 'Cycle-1-Day-1-workflow-template.docx'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS = {'w': W}
def tag(s): return f'{{{W}}}{s}'
def paragraph(text='', bold=False, keep=False):
    p = E.Element(tag('p'))
    pr = E.SubElement(p, tag('pPr'))
    E.SubElement(pr, tag('spacing'), {tag('before'): '0', tag('after'): '60', tag('line'): '240', tag('lineRule'): 'auto'})
    if keep: E.SubElement(pr, tag('keepNext'))
    r = E.SubElement(p, tag('r'))
    rp = E.SubElement(r, tag('rPr'))
    E.SubElement(rp, tag('rFonts'), {tag('ascii'): 'Arial', tag('hAnsi'): 'Arial'})
    E.SubElement(rp, tag('sz'), {tag('val'): '17'})
    E.SubElement(rp, tag('color'), {tag('val'): '000000'})
    if bold: E.SubElement(rp, tag('b'))
    E.SubElement(r, tag('t')).text = text
    return p

with ZipFile(SOURCE) as z:
    data = {n: z.read(n) for n in z.namelist()}
root = E.fromstring(data['word/document.xml'])
body = root.find('w:body', NS)
tables = body.findall('w:tbl', NS)
orders = tables[1]
base = deepcopy(orders.findall('w:tr', NS)[1])
for row in orders.findall('w:tr', NS)[1:]: orders.remove(row)
header = orders.find('w:tr', NS)
hp = header.find('w:trPr', NS)
if hp is None: hp = E.SubElement(header, tag('trPr'))
E.SubElement(hp, tag('tblHeader'))
sections = ['Study and Visit', 'Administrative', 'Safety', 'Treatment Recommendations',
            'Procedures and Imaging', 'Labs', 'Research Samples', 'Drug Administration',
            'Dose Modification', 'Procedure Sequence', 'Timing Schedule', 'Local Instructions']
for section in sections:
    row = deepcopy(base)
    for i, cell in enumerate(row.findall('w:tc', NS)):
        for child in list(cell):
            if child.tag != tag('tcPr'): cell.remove(child)
        if i == 3:
            cell.append(paragraph(section, bold=True, keep=True))
            cell.append(paragraph())
            if section == 'Study and Visit': cell.append(paragraph('Diagnosis: ______________________________'))
        else: cell.append(paragraph())
    orders.append(row)
for table in tables[2:]: body.remove(table)
for p in list(body.findall('w:p', NS)): body.remove(p)
body.insert(0, paragraph('DRAFT — FOR REVIEW', bold=True))
body.insert(list(body).index(orders), paragraph())
body.insert(list(body).index(body.find('w:sectPr', NS)), paragraph())
for node in root.xpath('//w:trHeight | //w:cantSplit', namespaces=NS): node.getparent().remove(node)
data['word/document.xml'] = E.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
CT = 'http://schemas.openxmlformats.org/package/2006/content-types'
types = E.fromstring(data['[Content_Types].xml'])
for e in list(types):
    if e.get('PartName', '').endswith('.png'): types.remove(e)
E.SubElement(types, f'{{{CT}}}Default', Extension='png', ContentType='image/png')
data['[Content_Types].xml'] = E.tostring(types, xml_declaration=True, encoding='UTF-8', standalone=True)
with ZipFile(OUT, 'w', compression=ZIP_DEFLATED) as z:
    for name, content in data.items():
        if not name.endswith('/'): z.writestr(name, content)
with ZipFile(SOURCE) as a, ZipFile(OUT) as b:
    changed = [n for n in a.namelist() if not n.endswith('/') and a.read(n) != b.read(n)]
assert set(changed) == {'word/document.xml', '[Content_Types].xml'}, changed
assert not root.xpath('//w:t[contains(text(), "[")]', namespaces=NS)
(HERE/'template-repair-checks.json').write_text(json.dumps({'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(), 'changed_parts':changed, 'output':str(OUT), 'placeholder_count':0},indent=2))
print(OUT)
