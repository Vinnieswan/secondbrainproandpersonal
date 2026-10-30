const $ = (selector, root = document) => root.querySelector(selector);
const main = $('#main');
const dialog = $('#detail-dialog');
const state = {view: 'overview', data: {}, contactSearch: '', contactUnit: '', contactGift: '', sourceSearch: '', sourceType: '', transcript: '', transcriptQuery: '', currentMatch: -1, matches: []};
const views = ['overview', 'workflows', 'stakeholders', 'engagement', 'evidence', 'transcript'];
const escapeHTML = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'}[c]));
const array = value => Array.isArray(value) ? value : value == null ? [] : [value];
const string = value => typeof value === 'string' || typeof value === 'number' ? String(value) : Array.isArray(value) ? value.map(string).join(' · ') : value && typeof value === 'object' ? Object.values(value).map(string).filter(Boolean).join(' · ') : '';
const keyLabel = key => key.replace(/([a-z])([A-Z])/g, '$1 $2').replace(/[_-]/g, ' ').replace(/^./, c => c.toUpperCase());
const externalURL = value => {try {const u = new URL(value); return ['https:', 'http:'].includes(u.protocol) ? u.href : null;} catch {return null;}};
const localDocument = value => typeof value === 'string' && /^documents\/[a-zA-Z0-9_./ %()—-]+$/.test(value) && !value.split('/').includes('..') ? value : null;
const link = (url, label, className = '') => externalURL(url) ? `<a class="${className}" href="${escapeHTML(externalURL(url))}" target="_blank" rel="noopener noreferrer">${escapeHTML(label)}</a>` : escapeHTML(label);
const badge = (label, kind = '') => `<span class="tag ${kind ? `tag-${kind}` : ''}">${escapeHTML(label)}</span>`;
const text = value => `<p>${escapeHTML(string(value))}</p>`;
function sourceLinks(values, limit = 5) {
  const urls = [...new Set(array(values).flatMap(v => typeof v === 'string' ? [v] : v?.url ? [v.url] : []))].filter(externalURL);
  if (!urls.length) return '';
  return `<div class="source-links" aria-label="Sources">${urls.slice(0, limit).map(url => {const s = state.data.sources.find(s => s.url === url); const host = new URL(url).hostname.replace(/^www\./, ''); return link(url, s?.date ? `${host} · ${s.date}` : host);}).join('')}</div>`;
}
function rich(value) {
  if (value == null || value === '') return '<p class="muted">Not established.</p>';
  if (typeof value !== 'object') return text(value);
  if (Array.isArray(value)) return `<ul>${value.map(v => `<li>${typeof v === 'object' ? rich(v) : escapeHTML(v)}</li>`).join('')}</ul>`;
  return `<dl class="detail-dl">${Object.entries(value).filter(([k]) => !['sources','source','url','id'].includes(k)).map(([k,v]) => `<dt>${escapeHTML(keyLabel(k))}</dt><dd>${typeof v === 'object' ? rich(v) : escapeHTML(v)}</dd>`).join('')}</dl>${sourceLinks(value.sources || value.source || value.url)}`;
}
function heading(kicker, title, description, actions = '') {
  return `<div class="page-heading"><div><span class="eyebrow">${escapeHTML(kicker)}</span><h1>${escapeHTML(title)}</h1><p>${escapeHTML(description)}</p></div>${actions ? `<div class="page-heading-actions">${actions}</div>` : ''}</div>`;
}
function section(title, content, subtitle = '', cls = '') {
  return `<section class="section ${cls}"><div class="section-heading"><h2>${escapeHTML(title)}</h2>${subtitle ? `<p>${escapeHTML(subtitle)}</p>` : ''}</div>${content}</section>`;
}
function detailSection(title, value, sources = []) {
  return `<section class="detail-section"><h3>${escapeHTML(title)}</h3>${rich(value)}${sourceLinks(sources)}</section>`;
}
function openDialog(title, kicker, content) {
  $('#dialog-title').textContent = title;
  $('#dialog-kicker').textContent = kicker;
  $('#dialog-body').innerHTML = content;
  dialog.showModal();
  dialog.scrollTop = 0;
  $('#close-dialog').focus();
}
$('#close-dialog').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => {if (event.target === dialog) {const r = dialog.getBoundingClientRect(); if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) dialog.close();}});

function overview() {
  const a = state.data.account, p = a.pov || {}, b = a.business || {};
  const workflows = array(a.workflows);
  main.innerHTML = heading('Account brief', 'FM account workspace', 'A working point of view on claims capacity, customer recovery and the role of document preparation.', '<button class="button button-subtle" data-action="print">Print brief</button>') +
  `<section class="hero" aria-label="Lead account hypothesis"><div class="hero-main"><div class="tags">${badge('Working hypothesis','hypothesis')}${badge('Claims preparation')}</div><h2>More capacity for customer recovery.</h2><p>${escapeHTML(p.businessHypothesis || p.headline)}</p>${sourceLinks(p.sources)}<div class="source-links"><a href="#workflows">Explore the workflow hypotheses</a></div></div><aside class="hero-meta"><div><div class="metric-label">Account stage</div><div class="metric-value">Discovery target</div><div class="metric-note">No qualified buying need established</div></div><div><div class="metric-label">Primary measure</div><div class="metric-value">Preparation hours per claim</div><div class="metric-note">Including verification and correction</div></div><div><div class="metric-label">Buying route to validate</div><div class="metric-value">Claims operations + enterprise AI</div></div></aside></section>` +
  `<div class="grid grid-3 pov-grid">${[['Why change',p.whyChange],['Why now',p.whyNow],['Why Atlas',p.whyAtlas]].map(([title,value]) => `<article class="card pov-card"><span class="eyebrow">${title}</span>${rich(value)}</article>`).join('')}</div>` +
  section('How FM makes money', `<div class="split-section"><article class="card"><h3>Insurance backed by loss prevention</h3><p class="muted small">${escapeHTML(b.summary)}</p><div class="flow"><div class="flow-step"><div class="step-number">01 / Earn</div><h4>Premiums and investments</h4><p>Customers pay to transfer property and business-interruption risk. FM also earns investment and fee-related income.</p></div><div class="flow-step"><div class="step-number">02 / Prevent</div><h4>Engineering and resilience</h4><p>FM helps clients understand hazards and reduce loss exposure before a claim occurs.</p></div><div class="flow-step"><div class="step-number">03 / Recover</div><h4>Claims and customer support</h4><p>When a covered loss occurs, claims teams help assess the loss and support recovery.</p></div></div>${sourceLinks(b.sources || array(b.financials).map(f=>f.source))}</article><article class="card"><h3>Products and customer value</h3><div class="product-list">${array(b.products).slice(0,4).map(v => `<div><h4>${escapeHTML(v.name || v.title)}</h4><p>${escapeHTML(v.description || v.customerProblem)}</p>${sourceLinks(v.sources,2)}</div>`).join('')}</div></article></div>`) +
  section('Revenue in context', `<div class="grid grid-4">${array(b.financials).map(f=>`<article class="card"><div class="metric-label">${escapeHTML(f.label)}</div><div class="scenario-value">${escapeHTML(f.value)}</div><p class="small muted">${escapeHTML(f.period)} · ${escapeHTML(f.status)}</p>${sourceLinks(f.source,1)}</article>`).join('')}</div>`, 'Audited FY2025 figures; gross in-force premiums are not revenue') +
  section('Other products and services', `<details><summary>Explore cargo, equipment reinsurance, consulting and approvals</summary><div class="detail-content product-list">${array(b.products).slice(4).map(v=>`<div><h3>${escapeHTML(v.name)}</h3><p>${escapeHTML(v.description)}</p><p>${escapeHTML(v.customerProblem)}</p>${sourceLinks(v.sources)}</div>`).join('')}</div></details>`) +
  section('Where to focus', `<div class="workflow-list">${workflows.slice(0,2).map(workflowCard).join('')}</div>`, 'Ranked for discovery; ownership and economics remain unconfirmed') +
  section('A financial scenario to test', `<article class="card"><div class="tags">${badge('Illustrative assumptions','warning')}${badge('Capacity value, not a forecast')}</div><p class="small muted" style="margin-top:12px">The saved example assumes preparation is 25% of eligible claims-handling labor and reduces that effort by 20%. Adjust the assumptions to see the arithmetic.</p><div class="scenario"><div class="scenario-controls"><div><label class="range-label" for="prep-share">Preparation share <output id="prep-value" for="prep-share">25%</output></label><input id="prep-share" type="range" min="0" max="100" value="25" aria-label="Preparation share of eligible labor"></div><div><label class="range-label" for="effort-reduction">Net preparation-effort reduction <output id="reduction-value" for="effort-reduction">20%</output></label><input id="effort-reduction" type="range" min="0" max="100" value="20" aria-label="Net preparation effort reduction"></div><div><label class="range-label" for="eligible-cost">Annual eligible labor cost (USD)</label><input id="eligible-cost" class="scenario-cost" type="number" min="0" max="1000000000" step="1000" value="1000000"></div></div><div class="scenario-output" aria-live="polite"><span class="metric-label">Illustrative annual capacity value</span><div class="scenario-value" id="capacity-value">$50,000</div><p id="capacity-assumptions">25% preparation share × 20% effort reduction × $1,000,000 eligible labor.</p><div class="metric-value" id="efficiency-value">5% labor-efficiency improvement</div><p>Unchanged payroll creates capacity, not cash savings. A profit benefit requires actual spending avoided or reduced, less solution and implementation costs.</p></div></div><div class="callout callout-warning" style="margin-top:20px">These are assumptions, not FM volumes, budgets, savings or margin targets. The scenario excludes claim payouts and company-wide margins.</div></article>`) +
  section('What still needs to be true', `<div class="grid grid-3"><article class="card"><h3>A recurring constraint</h3><p class="small muted">Preparation must still consume meaningful time after FM’s existing tools and pilots.</p></article><article class="card"><h3>A net gain in capacity</h3><p class="small muted">Less preparation must outweigh new verification, correction and workflow overhead.</p></article><article class="card"><h3>A viable path to use</h3><p class="small muted">A process owner, appropriate data access and an approved application or integration path must exist.</p></article></div>`) +
  `<div class="legend">${badge('Evidence','evidence')} Source-backed process or announcement ${badge('Inference','info')} Reasoned interpretation ${badge('Hypothesis','hypothesis')} Requires customer validation</div>`;
  ['prep-share','effort-reduction','eligible-cost'].forEach(id => $('#'+id).addEventListener('input', updateScenario));
}
function updateScenario() {
  const prep = Number($('#prep-share').value), reduction = Number($('#effort-reduction').value), rawCost = Number($('#eligible-cost').value);
  const cost = Math.max(0, Math.min(1e9, Number.isFinite(rawCost) ? rawCost : 0));
  const efficiency = prep * reduction / 100;
  $('#prep-value').textContent = prep+'%'; $('#reduction-value').textContent = reduction+'%';
  $('#capacity-value').textContent = new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0}).format(cost * efficiency / 100);
  $('#efficiency-value').textContent = `${Number(efficiency.toFixed(2))}% labor-efficiency improvement`;
  $('#capacity-assumptions').textContent = `${prep}% preparation share × ${reduction}% effort reduction × ${new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0}).format(cost)} eligible labor.`;
}
function workflowCard(w) {
  return `<article class="workflow-card"><div class="rank">${escapeHTML(w.rank)}</div><div><h3>${escapeHTML(w.title)}</h3><p>${escapeHTML(string(w.businessProblem))}</p><div class="tags">${badge(w.rank === 1 ? 'Lead discovery hypothesis' : w.rank === 2 ? 'Secondary hypothesis' : 'Alternative hypothesis', 'hypothesis')}${badge(string(w.status || 'Unvalidated'))}</div></div><div class="workflow-actions"><button class="button button-subtle" data-workflow="${escapeHTML(w.id)}">Review hypothesis</button></div></article>`;
}
function workflows() {
  main.innerHTML = heading('Where Atlas could help', 'Workflow hypotheses', 'Ranked by the strength of the documented process and its potential connection to FM’s business outcomes. A plausible workflow is still a hypothesis.') +
  `<div class="callout">Claims preparation became the lead hypothesis after the podcast described specific information-gathering work. Engineering packet checks remain a secondary route. Compare each idea with FM’s existing automation.</div>` +
  `<div class="workflow-list section">${array(state.data.account.workflows).map(workflowCard).join('')}</div>` +
  section('Atlas product boundaries', `<div class="card">${rich(state.data.account.product)}</div>`, 'Saved product understanding; confirm current capabilities before an evaluation');
}
function showWorkflow(id) {
  const w = state.data.account.workflows.find(w=>w.id===id); if(!w)return;
  openDialog(w.title, `Hypothesis ${w.rank} / ${w.status || 'Unvalidated'}`,
  detailSection('Business problem and evidence',w.businessProblem,w.sources) + detailSection('Evidence that the process exists',w.evidence) +
  detailSection('Likely current process',w.currentProcess) + detailSection('Documents and information',w.documents) +
  detailSection('Potential Atlas workflow',w.atlasSteps) + detailSection('Outputs and downstream actions',w.outputs) +
  detailSection('Human review',w.humanReview) + detailSection('Ownership to validate',w.owners) + detailSection('Impact and measures',w.impact) +
  detailSection('Validation metrics',w.metrics) + detailSection('Why FM might prioritize it now',w.whyNow) +
  detailSection('Alternatives and objections',w.alternatives) + detailSection('Reasons to reject the hypothesis',w.poorFit) + detailSection('Discovery questions',w.questions));
}
function stakeholders() {
  const units = [...new Set(state.data.stakeholders.map(s=>string(s.unit)).filter(Boolean))].sort();
  main.innerHTML = heading('People and buying roles', 'Stakeholder map', 'Potential process owners, technical evaluators and executive routes. Inclusion does not establish a relationship, champion or purchasing authority.') +
  `<div class="callout small">Jeevan Pendli is explicitly marked as a gift candidate at Vinnie’s request. Earlier “Yes” entries in the sheet represent executive-routing priority. Gift preferences and ownership qualifications are preserved in each contact’s details.</div>` +
  `<div class="toolbar"><input class="search-field" id="contact-search" type="search" placeholder="Search name, role or workflow" aria-label="Search stakeholders" value="${escapeHTML(state.contactSearch)}"><label>Function<select id="contact-unit"><option value="">All functions</option>${units.map(u=>`<option ${state.contactUnit===u?'selected':''} value="${escapeHTML(u)}">${escapeHTML(u)}</option>`).join('')}</select></label><label>Priority<select id="contact-gift"><option value="">All contacts</option><option value="yes" ${state.contactGift==='yes'?'selected':''}>Yes in sheet</option><option value="nominated" ${state.contactGift==='nominated'?'selected':''}>User-nominated gift</option></select></label><span class="results-count" id="contact-count" role="status"></span></div><div id="contact-results"></div>`;
  $('#contact-search').addEventListener('input',e=>{state.contactSearch=e.target.value;renderContacts();});
  $('#contact-unit').addEventListener('change',e=>{state.contactUnit=e.target.value;renderContacts();});
  $('#contact-gift').addEventListener('change',e=>{state.contactGift=e.target.value;renderContacts();});
  renderContacts();
}
const nominated = s => s.giftNominated === true;
function renderContacts() {
  const q=state.contactSearch.trim().toLowerCase();
  const found=state.data.stakeholders.filter(s=>(!q||[s.name,s.title,s.unit,s.useCase,s.relevance].map(string).join(' ').toLowerCase().includes(q))&&(!state.contactUnit||string(s.unit)===state.contactUnit)&&(!state.contactGift||(state.contactGift==='yes'?string(s.giftTier).toLowerCase()==='yes':nominated(s))));
  $('#contact-count').textContent=`${found.length} of ${state.data.stakeholders.length} contacts`;
  $('#contact-results').innerHTML=found.length?`<div class="table-wrap"><table><caption class="visually-hidden">FM stakeholder targets</caption><thead><tr><th scope="col">Person / role</th><th scope="col">Function</th><th scope="col">Workflow</th><th scope="col">Priority / gift</th><th scope="col">Profile</th></tr></thead><tbody>${found.map(s=>`<tr><td><button class="button button-inline person-name" data-contact="${escapeHTML(s.id)}">${escapeHTML(s.name)}</button><span class="person-role">${escapeHTML(s.title)}</span></td><td>${escapeHTML(s.unit)}</td><td class="person-usecase">${escapeHTML(s.useCase)}</td><td>${nominated(s)?badge('Gift: Yes','positive'):badge(string(s.giftTier).toLowerCase()==='yes'?'Exec priority':'Not prioritized')}<div class="small muted" style="margin-top:6px">${escapeHTML(s.atlasRole || 'Unconfirmed')}</div></td><td class="nowrap">${s.linkedin?link(s.linkedin,'LinkedIn'):'Not verified'}</td></tr>`).join('')}</tbody></table></div>`:`<div class="empty-state">No contacts match these filters. Try a name, function or different priority.</div>`;
}
function showContact(id) {
  const s=state.data.stakeholders.find(s=>s.id===id);if(!s)return;
  openDialog(s.name,s.title,
    `<div class="tags">${badge(s.atlasRole||'Ownership unconfirmed','info')}${badge(nominated(s)?'Gift candidate: Yes':`Sheet priority: ${s.giftTier || 'Unconfirmed'}`)}</div>`+
    detailSection('Potential account relevance',s.relevance)+detailSection('Business function',s.unit)+detailSection('Proposed use case',s.useCase)+
    `<section class="detail-section"><h3>Contact details</h3><dl class="detail-dl"><dt>LinkedIn</dt><dd>${s.linkedin?link(s.linkedin,s.linkedin):'Not verified'}</dd><dt>Work email</dt><dd>${escapeHTML(s.email||'Not verified')}</dd>${s.phone?`<dt>Phone</dt><dd>${escapeHTML(s.phone)}</dd>`:''}${s.dnc!==undefined?`<dt>Source DNC flag</dt><dd>${escapeHTML(string(s.dnc))}</dd>`:''}</dl></section>`+
    detailSection('Gift / priority meaning',s.giftMeaning)+detailSection('Notes and qualifications',s.notes)+detailSection('Source provenance',s.provenance || s.roleEvidence || s.sourceNotes || 'Use the dated source notes; titles and provider contact details may require re-verification.',s.sources));
}
function engagement() {
  const a=state.data.activity;
  main.innerHTML=heading('From interest to evidence', 'Engagement plan', 'Find a process owner, validate a remaining preparation constraint and agree a measurable evaluation before qualifying an opportunity.')+
  `<div class="grid grid-4">${[['1','Identify','Claims owner + AI counterpart'],['2','Observe','Walk through a real preparation task'],['3','Measure','Baseline time, correction and quality'],['4','Qualify','Confirm value, ownership and buying path']].map(([n,t,d])=>`<div class="card"><div class="eyebrow">Step ${n}</div><h3 style="margin-top:10px">${t}</h3><p class="small muted" style="margin-top:7px">${d}</p></div>`).join('')}</div>`+
  section('A credible first conversation', `<div class="grid grid-2"><article class="card"><span class="eyebrow">Opening question</span><p style="margin-top:12px">${escapeHTML(a.engagement?.opener || '')}</p><p class="small muted">${escapeHTML(a.engagement?.followUp || '')}</p>${sourceLinks(a.engagement?.sources)}</article><article class="card"><span class="eyebrow">Proof to seek</span><p style="margin-top:12px">${escapeHTML(a.engagement?.proof || '')}</p><p class="small muted">${escapeHTML(a.engagement?.gift || '')}</p></article></div>`) +
  section('Recommended next steps',`<div class="card">${array(a.nextSteps).map((n,i)=>`<div class="numbered-item"><span class="rank">${i+1}</span><div><h3>${escapeHTML(n.title||n.action||n.step||`Step ${i+1}`)}</h3>${rich(n)}${sourceLinks(n.sources)}</div></div>`).join('')}</div>`)+
  section('Questions to resolve',`<div>${array(a.openQuestions).map((q,i)=>`<details><summary>${escapeHTML(q.question||q.title||q.gap||string(q))}</summary><div class="detail-content">${rich(q)}</div></details>`).join('')}</div>`)+
  section('Recent AI initiatives',`<div class="grid grid-2">${array(a.aiInitiatives).map(n=>`<article class="card evidence-card"><div class="tags">${badge(n.date||'Source date unknown')}${badge(string(n.status||'Public announcement'),'info')}</div><h3>${escapeHTML(n.title||n.name||n.initiative)}</h3>${rich(n.summary||n.description||n.evidence||n)}${sourceLinks(n.sources||n.source||n.url)}</article>`).join('')}</div>`,'Public announcements are not proof of vendor demand')+
  section('How our point of view evolved',`<div class="card timeline">${array(a.decisions).map(n=>`<article class="timeline-row"><time>${escapeHTML(n.date||n.asOf||'Date not recorded')}</time><div><h3>${escapeHTML(n.title||n.decision||n.event)}</h3>${rich(n.summary||n.reason||n.detail||n)}${sourceLinks(n.sources)}</div></article>`).join('')}</div>`);
}
function evidence() {
  const types=[...new Set(state.data.sources.map(s=>s.type||'Source'))].sort();
  main.innerHTML=heading('Trace the point of view', 'Evidence library', 'Follow the original source links and download the saved research. Dates describe the source or snapshot; this site does not continuously refresh them.')+
    `<div class="toolbar"><input type="search" class="search-field" id="source-search" aria-label="Search sources" placeholder="Search source, topic or domain" value="${escapeHTML(state.sourceSearch)}"><label>Source type<select id="source-type"><option value="">All sources</option>${types.map(t=>`<option ${state.sourceType===t?'selected':''} value="${escapeHTML(t)}">${escapeHTML(t)}</option>`).join('')}</select></label><span class="results-count" id="source-count" role="status"></span></div><div id="source-results" class="grid grid-3"></div>`+
    section('Saved files',`<div class="card">${state.data.documents.map(documentRow).join('')}</div>`,'Available originals and derived snapshots, labeled by coverage')+
    section('Coverage and limitations',`<div class="card">${rich(state.data.account.coverage)}</div>`);
  $('#source-search').addEventListener('input',e=>{state.sourceSearch=e.target.value;renderSources();});
  $('#source-type').addEventListener('change',e=>{state.sourceType=e.target.value;renderSources();});renderSources();
}
function renderSources() {
  const q=state.sourceSearch.trim().toLowerCase();
  const found=state.data.sources.filter(s=>(!q||[s.title,s.url,s.scope,s.status].map(string).join(' ').toLowerCase().includes(q))&&(!state.sourceType||s.type===state.sourceType));
  $('#source-count').textContent=`${found.length} sources`;
  $('#source-results').innerHTML=found.length?found.map(s=>`<article class="card evidence-card"><div class="tags">${badge(s.type||'Source')}</div><h3>${link(s.url,s.title||new URL(s.url).hostname)}</h3><p>${escapeHTML(string(s.scope))}</p><a class="source-url" href="${escapeHTML(externalURL(s.url)||'#')}" target="_blank" rel="noopener noreferrer">${escapeHTML(s.url)}</a><div class="evidence-meta"><span>${escapeHTML(s.date||'Undated source')}</span><span>${escapeHTML(string(s.status||'Saved evidence'))}</span></div></article>`).join(''):`<div class="empty-state">No sources match. Try a topic such as claims, engineering or AI.</div>`;
}
function documentRow(d) {
  const path=localDocument(d.path);
  return `<div class="document-row"><div><strong>${escapeHTML(d.label||d.title||d.path)}</strong><p>${escapeHTML([d.kind,d.date].filter(Boolean).join(' · '))}</p><p>${escapeHTML(string(d.coverage))}</p></div>${path?`<a class="button button-subtle" href="./${escapeHTML(path)}" download>Download</a>`:'<span class="small muted">Original unavailable</span>'}</div>`;
}
async function transcriptView() {
  const docs=state.data.documents;
  const original=docs.find(d=>/podcast.*\.txt$|transcript.*\.txt$/i.test(d.path));
  const history=docs.filter(d=>/conversation|chat history|codex|visible.*history/i.test(d.label+' '+d.kind+' '+d.path));
  main.innerHTML=heading('Original source material','Podcast & conversation history','FM’s Sound Policy discussion with Jeremy Gallant on claims, automation and customer recovery. The full user-supplied transcript is preserved.')+
    `<div class="transcript-layout"><div><div class="transcript-toolbar"><input id="transcript-search" type="search" maxlength="100" placeholder="Find in transcript" aria-label="Find in podcast transcript"><span class="match-count" id="transcript-match-count" role="status">Full transcript</span><button class="button button-subtle" data-action="previous-match" aria-label="Previous match" disabled>Previous</button><button class="button button-subtle" data-action="next-match" aria-label="Next match" disabled>Next</button></div><article class="transcript" id="podcast-text" aria-label="Full public podcast transcript" tabindex="0"><p>Loading transcript…</p></article></div><aside class="transcript-aside"><section class="card"><span class="eyebrow">Source context</span><h3 style="margin-top:12px">Sound Policy from FM</h3><p style="margin-top:10px">Guest: Jeremy Gallant, SVP of Claims at the time of the recording.</p><p>Public podcast; not a Reducto customer meeting. Publication: April 19, 2026. Supplied in this chat on October 26.</p>${sourceLinks(['https://www.fm.com/insights/podcast-ai-automation-claims'])}${original?`<div style="margin-top:18px">${documentRow(original)}</div>`:''}</section><section class="card"><h3>Reading notes</h3><p style="margin-top:10px">Paragraph breaks follow the supplied “&gt;&gt;” turn delimiters. No speaker identities or timestamps have been invented.</p><p>The downloadable text preserves the original upload unchanged.</p></section></aside></div>`+
    section('Available conversation history',`<div class="card">${history.length?history.map(documentRow).join(''):'<p class="muted small">See the evidence library for available conversation exports.</p>'}</div>`,'User and assistant messages; tool traces and hidden content excluded');
  try {
    if(!state.transcript){if(!original||!localDocument(original.path))throw new Error('Transcript file missing from document index.'); const res=await fetch('./'+original.path);if(!res.ok)throw new Error(`Transcript request failed (${res.status}).`);state.transcript=await res.text();}
    if(state.view!=='transcript')return;
    renderTranscript(); $('#transcript-search').value=state.transcriptQuery;
    $('#transcript-search').addEventListener('input',e=>{state.transcriptQuery=e.target.value;renderTranscript();});
  }catch(error){if($('#podcast-text'))$('#podcast-text').innerHTML=`<p>Unable to load the transcript. ${escapeHTML(error.message)}</p>`;}
}
function renderTranscript() {
  let index=0; const q=state.transcriptQuery.trim(); const needle=q.toLocaleLowerCase();
  const html=state.transcript.split(/\s*>>\s*/).map((para,i)=>{
    let result='',position=0;const lower=para.toLocaleLowerCase();
    if(q){let found=lower.indexOf(needle,position);while(found!==-1&&index<2000){result+=escapeHTML(para.slice(position,found))+`<mark id="podcast-match-${index++}">${escapeHTML(para.slice(found,found+q.length))}</mark>`;position=found+q.length;found=lower.indexOf(needle,position);}}
    result+=escapeHTML(para.slice(position));return `<p class="${i?'speaker-turn':''}">${result}</p>`;
  }).join('');
  $('#podcast-text').innerHTML=html;state.matches=[...$('#podcast-text').querySelectorAll('mark')];state.currentMatch=-1;
  $('#transcript-match-count').textContent=q?`${index}${index===2000?'+':''} matches`:'Full transcript';
  document.querySelectorAll('[data-action$="-match"]').forEach(b=>b.disabled=!index);
  if(index)moveMatch(1);
}
function moveMatch(direction){if(!state.matches.length)return;if(state.currentMatch>=0)state.matches[state.currentMatch].removeAttribute('data-current');state.currentMatch=(state.currentMatch+direction+state.matches.length)%state.matches.length;const target=state.matches[state.currentMatch];target.dataset.current='true';target.scrollIntoView({block:'center',behavior:'auto'});$('#transcript-match-count').textContent=`${state.currentMatch+1} of ${state.matches.length} matches`;}

async function renderView() {
  const requested=location.hash.slice(1).split('?')[0];state.view=views.includes(requested)?requested:'overview';
  document.querySelectorAll('#navigation a').forEach(a=>{if(a.dataset.view===state.view)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
  main.classList.remove('view-fade');
  ({overview,workflows,stakeholders,engagement,evidence,transcript:transcriptView}[state.view])();
  main.classList.add('view-fade');document.title=`${{overview:'Overview',workflows:'Workflow hypotheses',stakeholders:'Stakeholders',engagement:'Engagement plan',evidence:'Evidence library',transcript:'Podcast & history'}[state.view]} · FM workspace`;
}
main.addEventListener('click',e=>{
  const workflow=e.target.closest('[data-workflow]'),contact=e.target.closest('[data-contact]'),action=e.target.closest('[data-action]');
  if(workflow)showWorkflow(workflow.dataset.workflow);if(contact)showContact(contact.dataset.contact);
  if(action?.dataset.action==='print')window.print();if(action?.dataset.action==='previous-match')moveMatch(-1);if(action?.dataset.action==='next-match')moveMatch(1);
});
window.addEventListener('hashchange',()=>{if(state.data.account){renderView();window.scrollTo({top:0,behavior:'auto'});main.focus({preventScroll:true});}});

try {
  const names=['account','stakeholders','sources','activity','documents'];
  const results=await Promise.all(names.map(async name=>{const response=await fetch(`./data/${name}.json`);if(!response.ok)throw new Error(`${name}.json could not be loaded (${response.status}).`);return [name,await response.json()];}));
  state.data=Object.fromEntries(results);
  for(const name of ['stakeholders','sources','documents'])if(!Array.isArray(state.data[name]))throw new Error(`${name}.json must contain an array.`);
  state.data.sources=state.data.sources.filter(s=>externalURL(s.url));
  $('#snapshot-label').textContent=`Snapshot · ${state.data.account.meta?.packagedAt || state.data.account.meta?.snapshotDate || 'Oct 30, 2026'}`;
  $('#research-dates').textContent = `Research: ${state.data.account.meta?.researchAsOf || 'See source dates'}. Contacts: ${state.data.account.meta?.contactsAsOf || 'See source dates'}.`;
  renderView();
} catch(error) {
  main.innerHTML=`<div class="error-state"><h1>Workspace unavailable</h1><p>${escapeHTML(error.message)}</p><p>Serve this folder through the included local server or your internal static host. Opening index.html directly as a file does not support loading the data files.</p><button class="button" id="retry-load" style="margin-top:18px">Try again</button></div>`;$('#retry-load').addEventListener('click',()=>location.reload());
}
