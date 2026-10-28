from pathlib import Path
import csv, json
from docx import Document
from docx.shared import Pt

BASE = Path(__file__).resolve().parent
row = next(csv.DictReader((BASE/'final-results.csv').open()))
sections = {s['section']:s for s in json.loads(row['section_content'])}
doc = Document(BASE/'Cycle-1-Day-1-workflow-template.docx')
def set_text(p, text, bold=False):
    p.text = text
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_together = False
    for r in p.runs:
        r.font.name = 'Arial'; r.font.size = Pt(8.5); r.bold = bold

for tr in doc.tables[1].rows[1:]:
    cell = tr.cells[3]
    name = cell.paragraphs[0].text
    lines = row['header_content'].splitlines() if name == 'Study and Visit' else sections[name]['content'].split('\n\n')
    if not any(lines): lines = ['No source-supported instructions supplied; see Unresolved Items for Review.']
    for i, line in enumerate(lines):
        if line.endswith(' | Source: '): line = line[:-11] + ' | Citation not supplied — verify against protocol.'
        p = cell.paragraphs[1] if i == 0 else cell.add_paragraph()
        set_text(p, line)

doc.add_page_break()
set_text(doc.add_paragraph(), 'Unresolved Items for Review', True)
set_text(doc.add_paragraph(), 'DRAFT — FOR REVIEW. Not approved for clinical use. All 18 extracted instructions require source verification; no page citations were supplied. The retained hospital policy panel is template content and must be confirmed locally.')
set_text(doc.add_paragraph(), 'Configuration: October 5 template and profile matching repair. ' + row['workflow_revision'])
for line in row['review_notes'].splitlines():
    if not line.strip() or line.startswith('Unresolved coverage topics:') or line.startswith('DRAFT'): continue
    set_text(doc.add_paragraph(), line)
set_text(doc.add_paragraph(), 'Institution-specific instructions were not supplied as an extraction source.')
doc.save(BASE/'Locally-verified-review-draft.docx')
print(BASE/'Locally-verified-review-draft.docx')
