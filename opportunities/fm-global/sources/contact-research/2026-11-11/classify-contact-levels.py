import json,csv,collections
from pathlib import Path
base=Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/fm-global');ev=base/'sources/contact-research/2026-11-11';out=base/'deliverables/2026-11-11-contact-hunt';rows=json.loads((ev/'final-50.json').read_text())
low=['Miranda Roth','Jay Baskaran','Romain Lestrade','Edward Mackay','Renata Fajgenbaum','Deanna Gajdik','Brenda Mora','Amir Chadeganipour','Heiko Stoffel','Hans Stooker','Emilie Calvez','Leonist Evans','Julie Del Toro','Paul Oberlander','Scott Danielewicz','Suman Acharya','Adi Narayana Madapakula']
mid=['Christian Pope Campbell','Ryan Wilkes','Sunny Verma','Erik Owsik','Volker Brühl','Alexandra Cadario','Colleen Wright Voegele','Sophie Gravereaux','Michael Scharf','Andrea Garske','April Gray','Benjamin Lin','Colin Lyon','Christopher Pink','Josh Martinez','Dean Beliveau','Michael Leasure','Jaap de Vries','Rojin Varghese','Lalit Tanwar','Tyrone Diaz']
high=['Jeremy Gallant','Toby Denbow','Benedict McKenna','Jean Broderick','Marty Semeraro','Jeevan Pendli','Pentti Tofte','Tara Long','Basem Neseim','Srinivasan Krishnamurthy','Andrew Bryson','Laurel Rudnick']
assert len(set(low+mid+high))==50 and set(low+mid+high)=={x['name'] for x in rows}
reasons={
'Christian Pope Campbell':'Working manager of Corporate Claims Support and a North America claims-support team; AVP title does not by itself establish executive buying authority.',
'Ryan Wilkes':'Principal product owner responsible for the portal/claims customer journey and delivery with clients and technology partners.',
'Sunny Verma':'Operations claims manager with regional team and workflow responsibilities; operating VP is treated as working management.',
'Erik Owsik':'Claims Finance product owner with prior claims-system implementation experience.',
'Volker Brühl':'Assistant operations manager with an adjuster team and contributions to global business rules.',
'Alexandra Cadario':'Assistant operations claims manager; current role denotes working management despite Operations VP designation.',
'Jeremy Gallant':'Senior vice president with global claims leadership responsibility.',
'Toby Denbow':'Vice president leading analytics technology/AI engineering capability; corporate technology function counterpart.',
'Miranda Roth':'Experienced senior adjuster; evidence supports hands-on claims work and policy education, not a formal team-management role.',
'Jay Baskaran':'Senior loss adjuster handling complex losses; managing claim files does not establish people or function leadership.',
'Colleen Wright Voegele':'Assistant claims manager with an explicitly described team of 11 direct reports.',
'Romain Lestrade':'Evidence describes individual large-loss adjustment and external-consultant coordination. Operations AVP title retained; internal management scope is unconfirmed.',
'Edward Mackay':'Senior hands-on adjuster coordinating outside experts on claim files; no internal team-management scope established.',
'Renata Fajgenbaum':'Senior individual contributor investigating and settling property/BI claims and assisting with claims preparation.',
'Sophie Gravereaux':'Paris operations claims manager leading a working claims department; regional operating VP scope.',
'Michael Scharf':'Senior claims lead with stated large-loss supervision, account coordination, mentoring and file-audit responsibilities.',
'Andrea Garske':'Australian operations claims manager leading claims work and a regional team; operating VP scope.',
'April Gray':'Newest provider experience identifies Operations Claims Manager from February 2026; exact office/scope still needs confirmation.',
'Benjamin Lin':'Asia operations claims manager with named adjuster reporting relationship; regional working management.',
'Colin Lyon':'Executive general adjuster with explicit large-loss oversight/mentoring responsibilities; operational senior lead rather than confirmed division head.',
'Christopher Pink':'London operations claims manager with evidence of team leadership and recruitment.',
'Josh Martinez':'San Francisco operations claims manager; regional working management despite Operations VP designation.',
'Benedict McKenna':'Division claims manager overseeing claims/adjustment across multiple regions.',
'Dean Beliveau':'Cargo claims manager with a specialist working-management role; precise VP designation is conflicting.',
'Jean Broderick':'Reported VP/Division Claims Manager suggests divisional leadership. Level remains provisional because precise scope is CRM-reported.',
'Deanna Gajdik':'Experienced frontline claims adjuster and mentor; mentoring alone does not establish a formal management role.',
'Brenda Mora':'Claims examiner in Dallas; current role is an individual-contributor assignment, regardless of long FM tenure.',
'Michael Leasure':'Senior general adjuster with explicit supervision and mentoring of other adjusters on large losses.',
'Amir Chadeganipour':'Senior claims adjuster with hands-on catastrophe-response work; no internal management responsibility verified.',
'Heiko Stoffel':'Senior general adjuster who teaches claims handling; available evidence does not establish a team/department leadership role.',
'Hans Stooker':'General adjuster working with complex multinational claims; no verified management scope.',
'Emilie Calvez':'General adjuster with policy-workshop participation; no verified internal management scope.',
'Leonist Evans':'Senior commercial claims adjuster and mentor; available evidence supports frontline claim work.',
'Julie Del Toro':'Senior claims examiner and mentor; no formal management or program-ownership evidence.',
'Paul Oberlander':'Reported financial claims examiner; current evidence supports an individual-contributor role, with exact responsibilities unverified.',
'Scott Danielewicz':'Newest provider experience says General Adjuster; individual claims practitioner rather than verified manager.',
'Jaap de Vries':'Principal innovation specialist with senior advisory/collaboration evidence. Staff VP title retained; organizational leadership is not established.',
'Marty Semeraro':'Reported VP/Head of AI Business Integration suggests corporate function leadership; precise scope remains partly title-reported.',
'Suman Acharya':'Senior GenAI engineer described as building solutions; no verified manager or product-owner responsibility.',
'Adi Narayana Madapakula':'Senior AI/ML engineer and team collaborator; technical implementation role without verified people-management scope.',
'Rojin Varghese':'Reported senior AI engineering manager; working technical-management tier, with exact scope requiring confirmation.',
'Lalit Tanwar':'Reported principal architect/forward-deployed engineering role; senior technical specialist tier with conflicting exact titles.',
'Jeevan Pendli':'Reported Staff VP of AI suggests senior functional leadership; classification is provisional because exact title/scope is not independently verified.',
'Pentti Tofte':'SVP overseeing innovation, analytics and AI across the organization.',
'Tara Long':'SVP/CIO overseeing enterprise technology strategy and architecture.',
'Basem Neseim':'Chief Digital Officer title places the role in corporate digital leadership; claims responsibility remains unverified.',
'Srinivasan Krishnamurthy':'SVP leading FM India operations and expansion.',
'Andrew Bryson':'SVP leading Engineering and Research.',
'Laurel Rudnick':'SVP/Chief Underwriting Officer responsible for underwriting and reinsurance.',
'Tyrone Diaz':'Reported VP/Operations Claims Manager; working operational-management tier, with precise responsibilities still unverified.'}
for x in rows:
 x['level']='Low' if x['name'] in low else 'Mid' if x['name'] in mid else 'High'
 x['level_reason']=reasons[x['name']];x['level_status']='Inferred from researched role/scope; not a verified reporting level or purchasing authority'
(ev/'final-50.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
mapping={x['name']:{'level':x['level'],'level_reason':x['level_reason'],'level_status':x['level_status']} for x in rows}
(ev/'contact-levels.json').write_text(json.dumps({'date':'2026-11-11','definitions':{'Low':'Frontline individual contributors, including experienced practitioners.','Mid':'Working managers, product owners and senior advisory/technical leads.','High':'Division/corporate executives and function heads.'},'counts':dict(collections.Counter(x['level'] for x in rows)),'contacts':mapping},ensure_ascii=False,indent=2)+'\n')
audit=json.loads((ev/'audit.json').read_text())
for x in audit:
 if x['name'] in mapping:x.update(mapping[x['name']])
(ev/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
# Add classification fields without losing any existing CSV columns or cell contents.
for filename,lookup in [('fm-global-50-contacts.csv',mapping),('fm-global-audit.csv',mapping)]:
 f=out/filename
 with f.open(newline='') as h:reader=csv.DictReader(h);old=list(reader);fields=reader.fieldnames
 newfields=[k for k in fields if k not in ['Level','Level rationale','Level status']]
 pos=newfields.index('Name')+1;newfields[pos:pos]=['Level','Level rationale','Level status']
 for row in old:
  m=lookup.get(row['Name'],{});row.update({'Level':m.get('level',''),'Level rationale':m.get('level_reason',''),'Level status':m.get('level_status','')})
 with f.open('w',newline='') as h:w=csv.DictWriter(h,fieldnames=newfields);w.writeheader();w.writerows(old)
# Grouped view with full names and original titles, preserving original rank within each level.
lines=['# FM contacts by organizational level','','Classified November 11, 2026 from the individual research already collected. These are prospecting judgments, not verified FM job grades or purchasing authority. Low describes organizational level, not experience, importance or contact quality.','']
for level,desc in [('Low','Frontline individual contributors, including experienced practitioners'),('Mid','Working managers, product owners and senior advisory/technical leads'),('High','Division/corporate executives and function heads')]:
 arr=[x for x in rows if x['level']==level];lines += [f'## {level} level — {len(arr)}', '',desc+'.','', '| Name | Current role | Classification rationale |','|---|---|---|']
 for x in arr:
  name=f"[{x['name']}]({x['linkedin_url']})" if x['linkedin_url'] else x['name'];lines.append(f"| {name} | {x['title'].replace('|','/')} | {x['level_reason']} |")
 lines += ['']
lines += ['FM operational VP claims managers are grouped as Mid where the available evidence shows working regional/team management. Romain Lestrade is Low based on evidenced individual adjustment work despite Operations AVP; Jaap de Vries is Mid based on senior advisory scope despite Staff VP. Reported-title limitations remain on Jean Broderick, Marty Semeraro, Jeevan Pendli and other flagged records.','']
(out/'fm-global-contacts-by-level.md').write_text('\n'.join(lines))
report=out/'fm-global-contact-research.md';t=report.read_text()
for x in rows:
 marker=f"### {x['rank']}. "
 start=t.index(marker);end=t.find('\n### ',start+1);end=len(t) if end<0 else end
 segment=t[start:end]
 tag=f"**Organizational level:** {x['level']}. {x['level_reason']}\n\n"
 if '**Organizational level:**' not in segment:
  firstgap=segment.index('\n\n');segment=segment[:firstgap+2]+tag+segment[firstgap+2:];t=t[:start]+segment+t[end:]
report.write_text(t)
summary=json.loads((ev/'summary.json').read_text());summary['levels']=dict(collections.Counter(x['level'] for x in rows));(ev/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary['levels']));print('All50 classified exactly once; original rank and research preserved.')
