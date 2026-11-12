from pathlib import Path
from collections import Counter
from datetime import datetime,timezone
import json,re,hashlib
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE=Path(__file__).resolve().parent
ACCOUNT=HERE.parents[1]
priority=json.loads((ACCOUNT/'deliverables/2026-11-12-outreach-priority/outreach-priority.json').read_text())['contacts']
by_name={r['name']:r for r in priority}
sequences=[]
for file in sorted(HERE.glob('copy-*.txt')):
    for block in file.read_text().split('@@ ')[1:]:
        lines=block.strip().splitlines();name=lines[0].strip();assert name in by_name,name
        first='Mary Lynn' if name=='Mary Lynn Bushman' else name.split()[0]
        emails=[]
        for step,line in enumerate(lines[1:],1):
            subject,content=line.split('|',1)
            paragraphs=content.split('~')
            body=f'Hi {first},\n\n'+'\n\n'.join(paragraphs)+'\n\nVinnie'
            words=len(re.findall(r"\b[\w]+(?:['’\-][\w]+)*\b",subject+' '+body))
            assert words<150,(name,step,words)
            assert 'Reducto' in body,(name,step)
            emails.append({'step':step,'subject':subject,'body':body,'words_including_subject':words})
        assert len(emails)==5,(name,len(emails))
        r=by_name[name]
        note='Use with existing sequence owner; do not start a parallel sequence.' if name in ['Ashok Chennuru','Rajeev Ranjan','Kiran Canchi'] else 'Stored email bounced; establish a valid professional contact route before use.' if name=='Naga Vellala' else 'Earlier call was brief/busy; do not describe this as an agreed follow-up.' if name=='Bryce Ott' else 'No prior relationship is assumed.'
        sequences.append({'name':name,'outreach_rank':r['outreach_rank'],'title_as_researched':r['title'],'personalization_basis':r['reason'],'research_limits':r['limits'],'routing_note':note,'sources':r['sources'].splitlines(),'emails':emails})
assert len(sequences)==50
assert len({s['name'] for s in sequences})==50 and set(s['name'] for s in sequences)==set(by_name)
sequences.sort(key=lambda s:s['outreach_rank'])
all_emails=[e for s in sequences for e in s['emails']]
assert len({e['body'] for e in all_emails})==250
subjects=Counter(e['subject'].casefold() for e in all_emails)
assert not [s for s,n in subjects.items() if n>1],[s for s,n in subjects.items() if n>1]
metadata={'prepared':'2026-11-12','account':'Elevance Health and researched Carelon/Wellpoint businesses','contacts':50,'emails_per_contact':5,'emails':250,
          'word_limit':'Each email, including subject, salutation and signature, is under 150 words.','sender':'Vinnie','status':'Drafts only; not sent, enrolled or uploaded to CRM.',
          'basis':'Previously saved contact research and outreach ranking. Proposed pain points are phrased as hypotheses or questions; personal/historical work is not represented as an employer deployment.',
          'copy_approach':'Five independently authored angles per person: current work, specific document failure or handoff, operating economics, integration/control boundary, and a focused next step. No numeric ROI, fabricated relationship or promised clinical outcome.'}
(HERE/'elevance-250-personalized-emails.json').write_text(json.dumps({'metadata':metadata,'sequences':sequences},ensure_ascii=False,indent=2)+'\n')
preface='''# Elevance Health — 250 personalized outreach emails

Prepared November 12, 2026 · Vinnie · 50 contacts × 5 emails

Each email is under 150 words including its subject, greeting and signature. Every contact has a distinct five-email sequence. The subjects are standalone; no prior reply or meeting is implied. These are drafts, with no sends or enrollments performed.

Internal sending notes: coordinate Ashok Chennuru and Rajeev Ranjan with James Gashi, and Kiran Canchi with Jon, because they already have active Healthcare SDR 'fy26 enrollments. The sequence is owned by Daniel Makela. Naga Vellala's stored address has bounced; establish a valid route before use. Bryce Ott's earlier busy call did not establish interest or an agreed follow-up.

Emails use the saved research and distinguish established work from questions about current responsibilities. No budget, quantified ROI, product dissatisfaction or specific queue ownership is assumed. For builders, the drafts qualify embedded document tools versus an Atlas operating workflow. Research references and caveats are in the appendix, separate from the copy. Live-data evaluation requirements remain a separate product/security discussion.

## Contact index

'''
parts=[preface]
for s in sequences:parts.append(f"{s['outreach_rank']}. {s['name']}\n")
parts.append('\n## Email sequences\n\n')
for s in sequences:
    parts.append(f"### {s['outreach_rank']}. {s['name']}\n\n{s['title_as_researched']}\n\n")
    for e in s['emails']:
        parts.append(f"#### Email {e['step']}\n\n**Subject: {e['subject']}**\n\n{e['body']}\n\n---\n\n")
parts.append('## Research and routing appendix — internal only\n\nDo not paste these notes into the email body. Source dates retain their original research dates; publication dates are not replaced with the drafting date.\n\n')
for s in sequences:
    parts.append(f"### {s['outreach_rank']}. {s['name']}\n\n**Why this sequence:** {s['personalization_basis']}\n\n**Evidence limits:** {s['research_limits']}\n\n**Routing:** {s['routing_note']}\n\n")
    parts.append(' · '.join(f'[Source {i}]({url})' for i,url in enumerate(s['sources'],1))+'\n\n')
md=''.join(parts)
(HERE/'elevance-250-personalized-emails.md').write_text(md)

doc=Document();sec=doc.sections[0]
sec.top_margin=Inches(.65);sec.bottom_margin=Inches(.6);sec.left_margin=Inches(.8);sec.right_margin=Inches(.8)
normal=doc.styles['Normal'];normal.font.name='Calibri';normal.font.size=Pt(10.5)
normal.paragraph_format.space_after=Pt(5);normal.paragraph_format.line_spacing=1.02
for h,size in [('Title',25),('Heading 1',18),('Heading 2',12),('Heading 3',11)]:
    doc.styles[h].font.name='Calibri';doc.styles[h].font.size=Pt(size);doc.styles[h].font.color.rgb=RGBColor.from_string('153E35')
    doc.styles[h].paragraph_format.keep_with_next=True
header=sec.header.paragraphs[0];header.text='ELEVANCE HEALTH  /  PROSPECTING DRAFTS';header.style=doc.styles['Caption']
footer=sec.footer.paragraphs[0];footer.alignment=2
footer.add_run('Vinnie · November 12, 2026  |  ')
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)
def bookmark(p,name,i):
    a=OxmlElement('w:bookmarkStart');a.set(qn('w:id'),str(i));a.set(qn('w:name'),name)
    b=OxmlElement('w:bookmarkEnd');b.set(qn('w:id'),str(i));p._p.insert(0,a);p._p.append(b)
def link(p,label,target,internal=False):
    el=OxmlElement('w:hyperlink')
    if internal:el.set(qn('w:anchor'),target)
    else:
        rid=p.part.relate_to(target,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
        el.set(qn('r:id'),rid)
    r=OxmlElement('w:r');pr=OxmlElement('w:rPr');color=OxmlElement('w:color');color.set(qn('w:val'),'155C49');pr.append(color);r.append(pr)
    t=OxmlElement('w:t');t.text=label;r.append(t);el.append(r);p._p.append(el)
doc.add_heading('250 personalized\noutreach emails',0)
doc.add_paragraph('Elevance Health · Carelon · Wellpoint',style='Subtitle')
doc.add_paragraph('50 contacts · Five emails each · Under 150 words per email')
doc.add_paragraph('Prepared for Vinnie · November 12, 2026')
doc.add_heading('Use of this document',1)
for paragraph in preface.split('## Contact index')[0].split('\n\n')[3:]:doc.add_paragraph(paragraph)
doc.add_paragraph('The contact index links to each sequence. Research and routing notes are in the appendix, outside the send-ready email copy.')
doc.add_page_break();doc.add_heading('Contact index',1)
for s in sequences:
    p=doc.add_paragraph();p.paragraph_format.space_after=Pt(3)
    link(p,f"{s['outreach_rank']:02d}  {s['name']}",f"contact_{s['outreach_rank']}",True)
for s in sequences:
    doc.add_page_break();p=doc.add_heading(f"{s['outreach_rank']:02d}  {s['name']}",1);bookmark(p,f"contact_{s['outreach_rank']}",s['outreach_rank'])
    p=doc.add_paragraph(s['title_as_researched']);p.style='Subtitle';p.paragraph_format.space_after=Pt(8)
    for e in s['emails']:
        p=doc.add_heading(f"Email {e['step']}",2)
        p=doc.add_paragraph();p.paragraph_format.keep_with_next=True;p.add_run('Subject: '+e['subject']).bold=True
        paras=e['body'].split('\n\n')
        for i,paragraph in enumerate(paras):
            p=doc.add_paragraph(paragraph)
            p.paragraph_format.keep_together=True
            p.paragraph_format.keep_with_next=i<len(paras)-1
        p.paragraph_format.space_after=Pt(13)
doc.add_page_break();doc.add_heading('Research and routing appendix',1)
doc.add_paragraph('Internal context only. Do not include these notes in outbound copy. Research dates retain their original provenance; current ownership, deployments and budgets are not assumed.')
for s in sequences:
    doc.add_heading(f"{s['outreach_rank']:02d}  {s['name']}",2)
    for label,key in [('Personalization basis','personalization_basis'),('Evidence limits','research_limits'),('Routing','routing_note')]:
        p=doc.add_paragraph();p.add_run(label+': ').bold=True;p.add_run(s[key])
    p=doc.add_paragraph()
    for i,url in enumerate(s['sources'],1):
        if i>1:p.add_run('  ·  ')
        link(p,f'Source {i}',url)
doc.save(HERE/'elevance-250-personalized-emails.docx')
saved=Document(HERE/'elevance-250-personalized-emails.docx')
assert sum(p.text=='Email 1' for p in saved.paragraphs)==50
assert sum(p.text.startswith('Subject: ') for p in saved.paragraphs)==250
assert all(e['subject'] in md and e['body'] in md for e in all_emails)
assert all(e['body'].replace('\n\n','\n') in '\n'.join(p.text for p in saved.paragraphs) for e in all_emails)
report={'checked_at':datetime.now(timezone.utc).isoformat(),'contacts':50,'emails':250,'unique_subjects':len(subjects),'unique_bodies':len(set(e['body'] for e in all_emails)),
        'min_words_including_subject':min(e['words_including_subject'] for e in all_emails),'max_words_including_subject':max(e['words_including_subject'] for e in all_emails),
        'all_emails_under_150':True,'all_contacts_have_five':True,'docx_subject_count':250,'markdown_and_word_copy_agree':True,
        'scope':'Structural/content checks; visual pagination requires a document renderer. No email send, enrollment or CRM write.',
        'files':{p.name:{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in HERE.glob('elevance-250-personalized-emails.*')}}
(HERE/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
