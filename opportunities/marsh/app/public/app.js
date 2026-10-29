(() => {
  'use strict';
  const data = window.MARSH_WORKSPACE;
  const main = document.querySelector('#main');
  const search = document.querySelector('#search');
  const nav = document.querySelector('#navigation');
  const escape = value => String(value ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const docURL = path => '#doc=' + encodeURIComponent(path);
  const external = (url, label, extra = '') => /^(https?:|mailto:|tel:)/i.test(url || '') ? `<a href="${escape(url)}" target="_blank" rel="noopener noreferrer" ${extra}>${escape(label)}</a>` : escape(label);
  const getDoc = path => data.documents.find(doc => doc.path === path);
  const pageHeader = (eyebrow, title, description = '') => `<div class="page-heading"><span class="eyebrow">${escape(eyebrow)}</span><h1>${escape(title)}</h1>${description ? `<p class="lede">${escape(description)}</p>` : ''}</div>`;
  const navItems = [['overview', 'Overview'], ['contacts', 'Contacts'], ['library', 'Documents']];
  nav.innerHTML = `<div class="nav-group">${navItems.map(([id, title]) => `<a href="#${id}">${title}${id === 'contacts' ? `<span>${data.contacts.length}</span>` : ''}</a>`).join('')}</div><div class="nav-group"><span class="eyebrow">Account research</span>${data.documents.filter(d => d.group === 'Account' && d.path !== 'README.md' && !d.path.startsWith('exports/')).map(d => `<a href="${docURL(d.path)}">${escape(d.title)}</a>`).join('')}</div>`;

  function overview() {
    main.innerHTML = pageHeader('Marsh Risk · Account research', 'Marsh account workspace', 'A focused view of the business, the potential workflow, and the people to involve.') + `
      <div class="status-line"><span class="pill">Discovery hypothesis</span><span>Research: Oct 22 · Latest content: Oct 27, 2026</span></div>
      <section class="lead-card"><span class="eyebrow">Current direction</span><h2>Start with claims preparation.</h2><p>Pursue a focused discovery conversation with Marsh Risk Claims Solutions about matching a claim cost schedule to supporting evidence.</p><p class="secondary">Advance only if the team demonstrates a material gap in its existing tools. No confirmed champion, budget, or buying timetable.</p><a class="button primary" href="${docURL('executive_brief.md')}">Read the executive brief</a></section>
      <div class="metrics"><a href="#contacts"><strong>${data.contacts.length}</strong><span>Supplied contacts</span></a><a href="#library"><strong>${data.documents.length}</strong><span>Research documents</span></a><a href="${docURL('hypotheses.md')}"><strong>5</strong><span>Workflow hypotheses</span></a></div>
      <section class="hypothesis"><span class="eyebrow">Business hypothesis · October 27</span><h2>Less preparation effort. More service capacity.</h2><p>${escape(data.hypothesis)}</p><a href="${docURL('hypotheses.md')}">Explore the workflow hypotheses</a></section>
      <div class="section-title"><h2>Start here</h2><a href="#library">All documents</a></div>
      <div class="resource-grid">${[
        ['stakeholder_map.md', 'Stakeholders and relationships', 'Find the operational owner, routing contacts, and evidence behind each role.'],
        ['engagement_plan.md', 'Engagement plan', 'Internal coordination, a discovery agenda, and qualification gates.'],
        ['open_questions.md', 'Open questions', 'The remaining evidence gaps and the conditions that could change the account view.'],
        ['research/business_strategy.md', 'Business and strategy', 'Corporate structure, economics, initiatives, and incumbent investments.'],
      ].map(([path, title, text]) => `<a class="resource-card" href="${docURL(path)}"><h3>${title}</h3><p>${text}</p><span>Open document</span></a>`).join('')}</div>
      <section class="explainer-link"><div><h2>How Marsh works</h2><p class="secondary">An interactive explanation of the business and its customers.</p></div><a class="button" href="files/exports/Marsh-business-explainer.html" target="_blank" rel="noopener">Open business explainer</a></section>`;
  }

  function renderDocument(path, anchor) {
    const doc = getDoc(path);
    if (!doc) { main.innerHTML = pageHeader('Workspace', 'Document not found') + '<a class="button" href="#library">Browse documents</a>'; return; }
    main.innerHTML = `<div class="document-actions"><a href="#library">All documents</a><a class="button" href="${doc.download}" download>Download source</a></div>${pageHeader(doc.group, doc.title)}<div class="document-layout"><article class="prose">${doc.html}</article><nav class="toc" aria-label="On this page"><span class="eyebrow">On this page</span>${doc.headings.map(h => `<a href="${docURL(path)}&anchor=${encodeURIComponent(h.id)}">${escape(h.text)}</a>`).join('')}</nav></div>`;
    for (const table of main.querySelectorAll('.prose table')) {
      const wrap = document.createElement('div'); wrap.className = 'table-scroll'; wrap.tabIndex = 0;
      wrap.setAttribute('role', 'region'); wrap.setAttribute('aria-label', 'Scrollable data table');
      table.before(wrap); wrap.append(table);
    }
    if (anchor) requestAnimationFrame(() => document.getElementById(anchor)?.scrollIntoView({ block: 'start' }));
  }

  function contactCard(c) {
    const flagged = /RETIRE|FLAG|UNVERIFIED/i.test(c.status_flag + ' ' + c.email_confidence);
    return `<article class="contact-card"><div class="contact-header"><h2>${escape(c.name)}</h2>${flagged ? '<span class="pill warning">Review before outreach</span>' : ''}</div><p class="contact-role">${escape(c.verified_current_title)}</p><p class="secondary">${escape(c.company_business_unit)}</p><dl><dt>Supplied status</dt><dd>${escape(c.status_flag)}</dd><dt>Email</dt><dd>${external('mailto:' + c.work_email, c.work_email)}<span class="field-note">${escape(c.email_confidence)}</span></dd><dt>Phone</dt><dd>${external('tel:' + c.phone, c.phone || 'Not supplied')}<span class="field-note">${escape(c.phone_line_type)} · ${escape(c.phone_source)}</span></dd></dl>${c.notes ? `<p class="contact-note">${escape(c.notes)}</p>` : ''}<div class="contact-links">${external(c.linkedin_url, 'LinkedIn')}${c.sf_record_url ? external(c.sf_record_url, 'Salesforce') : ''}${(c.source_links || '').split(' ; ').filter(Boolean).map((url, i) => external(url.trim(), 'Source ' + (i + 1))).join('')}</div></article>`;
  }

  function contacts() {
    main.innerHTML = pageHeader('People', 'Contacts', 'User-supplied enrichment from October 26, 2026. Roles, contact details, and verification labels retain their original source status.') + `<div class="contact-tools"><label for="contact-filter" class="sr-only">Filter contacts</label><input type="search" id="contact-filter" placeholder="Filter by name, role, region, or status…"><a class="button" href="files/research/imports/2026-10-26_marsh_contacts_enriched.csv" download>Download CSV</a></div><p class="result-count" id="contact-count" aria-live="polite"></p><div class="contact-grid" id="contact-grid"></div>`;
    const update = value => {
      const matches = data.contacts.filter(c => Object.values(c).join(' ').toLowerCase().includes(value.toLowerCase()));
      document.querySelector('#contact-count').textContent = `${matches.length} of ${data.contacts.length} contacts`;
      document.querySelector('#contact-grid').innerHTML = matches.length ? matches.map(contactCard).join('') : '<p class="empty">No matching contacts. Try another name, role, or region.</p>';
    };
    document.querySelector('#contact-filter').addEventListener('input', event => update(event.target.value)); update('');
  }

  function library() {
    const downloads = data.files.filter(f => /\.(csv|tsv|docx|html)$/.test(f.path));
    main.innerHTML = pageHeader('Library', 'Documents', 'The original Marsh research and exports, with their source dates and qualifications preserved.') + ['Account', 'Research', 'Evidence'].map(group => `<section class="library-group"><h2>${group}</h2><div class="document-list">${data.documents.filter(d => d.group === group).map(d => `<a href="${docURL(d.path)}"><span>${escape(d.title)}</span><span class="secondary">Read document</span></a>`).join('')}</div></section>`).join('') + `<section class="library-group"><h2>Original exports</h2><div class="document-list">${downloads.map(f => `<a href="${f.url}" download><span>${escape(f.name)}</span><span class="secondary">Download</span></a>`).join('')}</div></section>`;
  }

  function renderSearch(query) {
    const q = query.trim().toLowerCase(); if (!q) { renderRoute(false); return; }
    const docs = data.documents.filter(d => (d.title + ' ' + d.text).toLowerCase().includes(q));
    const people = data.contacts.filter(c => Object.values(c).join(' ').toLowerCase().includes(q));
    main.innerHTML = pageHeader('Search', `Results for “${query.trim()}”`, `${docs.length} documents · ${people.length} contacts`) + `<div class="search-results">${docs.map(d => { const index = d.text.toLowerCase().indexOf(q); const excerpt = d.text.slice(Math.max(0, index - 70), Math.max(0, index - 70) + 240).replace(/[#*|]/g, ''); return `<a class="search-result" href="${docURL(d.path)}"><span class="eyebrow">${escape(d.group)}</span><h2>${escape(d.title)}</h2><p>${escape(excerpt)}…</p></a>`; }).join('')}</div>${people.length ? '<h2 class="search-people">Matching contacts</h2><div class="contact-grid">' + people.map(contactCard).join('') + '</div>' : ''}${!docs.length && !people.length ? '<p class="empty">No matches. Try another search term.</p>' : ''}`;
    nav.querySelectorAll('a').forEach(link => link.removeAttribute('aria-current'));
  }

  function renderRoute(resetSearch = true) {
    if (resetSearch) search.value = '';
    const hash = location.hash.slice(1) || 'overview';
    if (hash === 'main') { main.focus(); return; }
    const params = new URLSearchParams(hash);
    if (params.has('doc')) renderDocument(params.get('doc'), params.get('anchor'));
    else if (hash === 'contacts') contacts();
    else if (hash === 'library') library();
    else overview();
    nav.querySelectorAll('a').forEach(link => {
      const active = link.hash === '#' + hash.split('&')[0];
      if (active) link.setAttribute('aria-current', 'page'); else link.removeAttribute('aria-current');
    });
    document.title = `${main.querySelector('h1')?.textContent || 'Marsh'} · Marsh workspace`;
    if (!params.get('anchor')) window.scrollTo(0, 0);
  }
  search.addEventListener('input', () => renderSearch(search.value));
  document.querySelector('#print').addEventListener('click', () => window.print());
  window.addEventListener('hashchange', () => renderRoute());
  document.addEventListener('keydown', event => { if ((event.ctrlKey || event.metaKey) && event.key === 'k') { event.preventDefault(); search.focus(); } });
  document.addEventListener('click', event => {
    const link = event.target.closest('a');
    if (link && link.origin === location.origin && link.pathname === location.pathname && link.hash === location.hash && search.value) {
      event.preventDefault(); renderRoute();
    }
  });
  renderRoute();
})();
