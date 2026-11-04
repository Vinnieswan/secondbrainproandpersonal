import { useCallback, useEffect, useRef, useState } from 'react';
import type { FormEvent, ReactNode } from 'react';
import { ArrowLeft, ArrowRight, ArrowUpRight, Bookmark, Building2, Check, CheckCheck, ChevronRight,
  CircleHelp, Clock3, Copy, Download, ExternalLink, FileText, Filter, GitBranch, Globe2,
  ListTodo, LoaderCircle, LogOut, Mail, MapPin, MessageSquare, Network, Phone, Search, Users, X } from 'lucide-react';
import type { Activity, ActivityMap, Affiliation, Contact, Filters, Snapshot, View } from './types.ts';
import { defaultFilters, exportContacts, filterContacts, makeSearch, readLocation } from './contacts.ts';
import { HypothesisPanel } from './HypothesisPanel.tsx';
import './hypotheses.css';

type Draft = Pick<Activity, 'status' | 'pinned' | 'notes' | 'nextCall' | 'version'>;
type Session = { authenticated: boolean; actor: string; mode: string };
class ApiError extends Error { status: number; constructor(message: string, status: number) { super(message); this.status = status; } }
async function api<T>(path: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(path, { credentials: 'same-origin', ...options,
    headers: { ...(options.body ? { 'Content-Type': 'application/json' } : {}), ...options.headers } });
  const data = await response.json();
  if (!response.ok) {
    if (response.status === 401 && path !== '/api/session' && path !== '/api/login') window.dispatchEvent(new Event('session-expired'));
    throw new ApiError(data.error || 'Please sign in to open the workspace.', response.status);
  }
  return data;
}
const initialLocation = readLocation(location.search);
const categories: Record<string, string> = { dgf: 'Global Forwarding', gpam: 'GPAM routes', gsc: 'Global service centers' };
const statusLabels: Record<string, string> = { not_started: 'Not started', planned: 'Planned', contacted: 'Contacted', follow_up: 'Follow up', not_relevant: 'Not relevant' };
const fromActivity = (activity?: Activity): Draft => ({ status: activity?.status || 'not_started', pinned: activity?.pinned || false,
  notes: activity?.notes || '', nextCall: activity?.nextCall || '', version: activity?.version || 0 });
const formatDate = (value: string) => new Date(value.length === 10 ? value+'T12:00:00Z' : value).toLocaleDateString('en-US',
  { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'America/New_York' });

function AffiliationBadge({ value, compact = false }: { value: Affiliation; compact?: boolean }) {
  return <span className={`badge ${value === 'supported' ? 'positive' : value === 'former' ? 'negative' : 'warning'}`}>
    {value === 'supported' ? <Check size={12} /> : value === 'former' ? <X size={12} /> : <CircleHelp size={12} />}
    {value === 'supported' ? compact ? 'Supported' : 'Affiliation supported' : value === 'former' ? 'Former DHL' : 'Verify affiliation'}
  </span>;
}
function OutsideLink({ href, children, className = '' }: { href: string; children: ReactNode; className?: string }) {
  return <a className={className} href={href} target="_blank" rel="noopener noreferrer">{children}<ArrowUpRight size={13} aria-hidden="true" /></a>;
}
function initials(name: string) { const parts = name.trim().split(/\s+/); return [parts[0], parts.at(-1)].map(p => p?.[0]).join(''); }

export function App() {
  const [session, setSession] = useState<Session | null>(null);
  const [loaded, setLoaded] = useState(false);
  const [failure, setFailure] = useState('');
  const [snapshot, setSnapshot] = useState<Snapshot | null>(null);
  const [activity, setActivity] = useState<ActivityMap>({});
  const [drafts, setDrafts] = useState<Record<string, Draft>>({});
  const [filters, setFilters] = useState<Filters>(initialLocation.filters);
  const [view, setView] = useState<View>(initialLocation.view);
  const [selectedId, setSelectedId] = useState(initialLocation.selectedId);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [mobile, setMobile] = useState(matchMedia('(max-width: 1050px)').matches);
  const [toast, setToast] = useState('');
  const [saving, setSaving] = useState(false);
  const [saveError, setSaveError] = useState('');
  const [showGuide, setShowGuide] = useState(false);
  const dialog = useRef<HTMLDialogElement>(null);
  const guideDialog = useRef<HTMLDialogElement>(null);

  const boot = useCallback(async () => {
    setFailure('');
    try { setSession(await api<Session>('/api/session')); }
    catch (error) {
      if (error instanceof ApiError && error.status === 401) {
        const response = await fetch('/api/session');
        setSession(await response.json());
      } else setFailure('The workspace is unavailable. Check your connection and retry.');
    } finally { setLoaded(true); }
  }, []);
  useEffect(() => { void boot(); }, [boot]);
  useEffect(() => {
    const expire = () => { setSession(null); setSnapshot(null); setActivity({}); setDrafts({}); setLoaded(true); setMobileOpen(false); };
    window.addEventListener('session-expired', expire);
    return () => window.removeEventListener('session-expired', expire);
  }, []);
  useEffect(() => {
    if (!session?.authenticated) return;
    let cancelled = false;
    void Promise.all([api<Snapshot>('/api/snapshot'), api<ActivityMap>('/api/activity')])
      .then(([data, saved]) => { if (!cancelled) { setSnapshot(data); setActivity(saved); setFailure(''); } })
      .catch(() => { if (!cancelled) setFailure('Could not load the contact map. Please retry.'); });
    const refresh = () => { void api<ActivityMap>('/api/activity').then(saved => { if (!cancelled) setActivity(saved); }).catch(() => {}); };
    window.addEventListener('focus', refresh);
    const timer = setInterval(refresh, 60_000);
    return () => { cancelled = true; clearInterval(timer); window.removeEventListener('focus', refresh); };
  }, [session]);
  useEffect(() => {
    const media = matchMedia('(max-width: 1050px)');
    const update = () => { setMobile(media.matches); if (!media.matches) setMobileOpen(false); };
    media.addEventListener('change', update);
    return () => media.removeEventListener('change', update);
  }, []);
  useEffect(() => {
    if (mobileOpen && mobile && snapshot) dialog.current?.showModal(); else dialog.current?.close();
  }, [mobileOpen, mobile, snapshot]);
  useEffect(() => { if (showGuide) guideDialog.current?.showModal(); else guideDialog.current?.close(); }, [showGuide]);
  useEffect(() => {
    const update = () => { const state = readLocation(location.search); setFilters(state.filters); setView(state.view); setSelectedId(state.selectedId); };
    window.addEventListener('popstate', update);
    return () => window.removeEventListener('popstate', update);
  }, []);
  useEffect(() => { history.replaceState(null, '', location.pathname+makeSearch(filters, view, selectedId)); }, [filters, view, selectedId]);
  useEffect(() => { if (!toast) return; const timer = setTimeout(() => setToast(''), 3500); return () => clearTimeout(timer); }, [toast]);
  useEffect(() => {
    const warn = (event: BeforeUnloadEvent) => { if (Object.keys(drafts).length) { event.preventDefault(); event.returnValue = ''; } };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [drafts]);

  const visible = snapshot ? filterContacts(snapshot.contacts, filters, activity, view) : [];
  const selected = visible.find(person => person.id === selectedId) || visible[0];
  const changeFilter = (key: keyof Filters, value: string) => { setFilters(old => ({ ...old, [key]: value })); setSelectedId(''); setSaveError(''); };
  const openPerson = (id: string) => { setSelectedId(id); setSaveError(''); if (mobile) setMobileOpen(true); };
  const openFromStructure = (id: string) => { setFilters(defaultFilters); setView('people'); setSelectedId(id); if (mobile) setMobileOpen(true); };
  const openCategory = (org: string, role = 'all') => { setFilters({ ...defaultFilters, org, role }); setView('people'); setSelectedId(''); };
  const clear = () => { setFilters(defaultFilters); setSelectedId(''); };
  const copy = async (text: string, message = 'Copied to clipboard') => {
    try { await navigator.clipboard.writeText(text); setToast(message); }
    catch { setToast('Clipboard is unavailable. Select and copy the text directly.'); }
  };
  const exportCsv = () => {
    const blob = new Blob(['\uFEFF'+exportContacts(visible)], { type: 'text/csv;charset=utf-8' });
    const url = URL.createObjectURL(blob); const anchor = document.createElement('a'); anchor.href = url;
    anchor.download = 'dhl-contacts.csv'; anchor.click(); URL.revokeObjectURL(url);
  };
  const save = async (person: Contact, overrides: Partial<Draft> = {}) => {
    setSaving(true); setSaveError('');
    const draft = { ...(drafts[person.id] || fromActivity(activity[person.id])), ...overrides };
    try {
      const result = await api<Activity>(`/api/activity/${encodeURIComponent(person.id)}`, { method: 'PUT', body: JSON.stringify(draft) });
      setActivity(old => ({ ...old, [person.id]: result }));
      setDrafts(old => { const next = { ...old }; delete next[person.id]; return next; });
      setToast('Saved. Available on your other devices.');
    } catch (error) { setSaveError(error instanceof Error ? error.message : 'Could not save. Your draft is still here.'); }
    finally { setSaving(false); }
  };
  const reloadActivity = async () => {
    try {
      setActivity(await api<ActivityMap>('/api/activity'));
      if (selected) setDrafts(old => { const next = { ...old }; delete next[selected.id]; return next; });
      setSaveError('');
    } catch { setSaveError('Could not reload saved notes. Your draft is still here.'); }
  };
  const logout = async () => {
    try { await api('/api/logout', { method: 'POST' }); setSession(null); setSnapshot(null); setDrafts({}); setActivity({}); }
    catch { setToast('Could not sign out. Please retry.'); }
  };

  if (!loaded) return <main className="center-state" role="status"><LoaderCircle className="spin" size={16} /><p>Opening your workspace…</p></main>;
  if (failure && !snapshot) return <main className="center-state"><h1>Could not open the contact map</h1><p>{failure}</p><button onClick={() => { setLoaded(false); void boot(); }}>Retry</button></main>;
  if (!session?.authenticated) return <Login mode={session?.mode || 'password'} onSuccess={boot} />;
  if (!snapshot) return <main className="center-state" role="status"><LoaderCircle className="spin" size={16} /><p>Loading the contact map…</p></main>;

  const callListCount = snapshot.contacts.filter(person => activity[person.id]?.pinned || ['planned','follow_up'].includes(activity[person.id]?.status)).length;
  const hasFilters = Object.keys(filters).some(key => filters[key as keyof Filters] !== defaultFilters[key as keyof Filters]);
  const detail = selected ? <ContactDetail person={selected} draft={drafts[selected.id] || fromActivity(activity[selected.id])}
    saved={activity[selected.id]} dirty={Boolean(drafts[selected.id])} saving={saving} error={saveError}
    update={patch => setDrafts(old => ({ ...old, [selected.id]: { ...(old[selected.id] || fromActivity(activity[selected.id])), ...patch } }))}
    save={overrides => { void save(selected, overrides); }} reload={() => { void reloadActivity(); }} copy={copy}
    onClose={mobile ? () => setMobileOpen(false) : undefined} /> : null;

  return <div className="app-shell">
    <a className="skip-link" href="#main">Skip to contacts</a>
    <nav className="sidebar" aria-label="Workspace">
      <a className="wordmark" href="/" aria-label="Reducto home"><img src="/brand/logo.svg" alt="Reducto" /></a>
      <div className="workspace-label">Sales workspace</div>
      <div className="project-identity"><span className="project-mark"><Building2 size={16} /></span><div><strong>DHL</strong><span>Account intelligence</span></div><ChevronRight size={13} /></div>
      <div className="navigation">
        <button className={view === 'people' ? 'active' : ''} onClick={() => { setView('people'); setSelectedId(''); }}><Users size={15} />People<span>{snapshot.meta.total}</span></button>
        <button className={view === 'structure' ? 'active' : ''} onClick={() => setView('structure')}><Network size={15} />DHL structure</button>
        <button className={view === 'list' ? 'active' : ''} onClick={() => { clear(); setView('list'); }}><ListTodo size={15} />My call list<span>{callListCount}</span></button>
      </div>
      <div className="sidebar-note"><GitBranch size={15} /><p>One account.<br />Separate buying paths.</p><button onClick={() => setView('structure')}>Understand the structure <ArrowRight size={13} /></button></div>
      <div className="sidebar-bottom"><button className="plain" onClick={() => setShowGuide(true)}><CircleHelp size={15} />About this workspace</button>
        <div className="user"><span className="avatar">J</span><div><strong>James</strong><span>Sales development</span></div><button className="icon-button" aria-label="Sign out" onClick={() => { void logout(); }}><LogOut size={15} /></button></div>
      </div>
    </nav>

    <main id="main" className="workspace-main">
      <header className="topbar"><span>Accounts <ChevronRight size={12} /> DHL <ChevronRight size={12} /><strong>{view === 'structure' ? 'Structure' : view === 'list' ? 'My call list' : 'People'}</strong></span>
        <div><span className="snapshot-date"><Clock3 size={13} />Snapshot · {formatDate(snapshot.meta.dataAsOf)}</span><button className="plain" onClick={() => setShowGuide(true)} aria-label="About this workspace"><CircleHelp size={16} /></button><button className="plain mobile-signout" aria-label="Sign out" onClick={() => { void logout(); }}><LogOut size={15}/></button></div>
      </header>
      {view === 'structure' ? <Structure snapshot={snapshot} openPerson={openFromStructure} openCategory={openCategory} /> : <>
        <section className="page-intro">
          <div><div className="eyebrow">DHL · Relationship intelligence</div><h1>{view === 'list' ? 'Your next conversations.' : 'Know who. Know why.'}</h1>
            <p>{view === 'list' ? 'Your saved contacts and follow-ups, available across devices.' : 'The people, the organization and the reason to start a conversation.'}</p></div>
          <div className="intro-actions"><button className="secondary" onClick={() => { void copy(location.origin+location.pathname+makeSearch(filters, view, selected?.id), 'View link copied'); }}><Copy size={14} />Copy view link</button>
            <button className="primary" onClick={exportCsv} disabled={!visible.length}><Download size={14} />Export view</button></div>
        </section>
        <HypothesisPanel callUrl={snapshot.meta.callUrl} diagramsUrl={snapshot.meta.diagramsUrl} explore={openCategory}/>
        <section className="metrics" aria-label="Contact coverage">
          <button onClick={clear}><span>People mapped</span><strong>{snapshot.meta.total}</strong><small>Across the saved roster</small></button>
          <button onClick={() => changeFilter('affiliation','supported')}><span>Affiliation supported</span><strong>{snapshot.meta.supported}</strong><small>Current-role evidence</small></button>
          <button onClick={() => changeFilter('affiliation','unverified')}><span>To verify</span><strong>{snapshot.meta.toVerify}</strong><small>Confirm before a DHL call</small></button>
          <button onClick={() => changeFilter('org','gpam')}><span>GPAM routes</span><strong>{snapshot.meta.gpam}</strong><small>Members, adjacent and historical</small></button>
          <button onClick={() => changeFilter('org','gsc')}><span>GSC contacts</span><strong>{snapshot.meta.gsc}</strong><small>Shared-service leadership</small></button>
        </section>
        <div className="working-context"><span className="context-icon"><MessageSquare size={15} /></span><p><strong>From Emon’s call:</strong> pair the application team with an operating sponsor, then confirm the first country adopter.</p><button onClick={() => setView('structure')}>See the model <ArrowRight size={13} /></button></div>
        <section className="directory" aria-label="Contact directory">
          <div className="filter-panel"><div className="search-box"><Search size={16} aria-hidden="true" /><label className="sr-only" htmlFor="search">Search contacts</label>
            <input id="search" type="search" placeholder="Search a person, role or country…" value={filters.q} onChange={event => changeFilter('q',event.target.value)} />
            {filters.q && <button className="icon-button" onClick={() => changeFilter('q','')} aria-label="Clear search"><X size={14} /></button>}</div>
            <div className="filters"><Filter size={14} aria-hidden="true" />
              <FilterSelect label="Organization" value={filters.org} onChange={value => changeFilter('org',value)} options={[['all','All organizations'],...Object.entries(categories)]} />
              <FilterSelect label="Region" value={filters.region} onChange={value => changeFilter('region',value)} options={[['all','All regions'],...Array.from(new Set(snapshot.contacts.map(person => person.region))).sort().map(value => [value,value])]} />
              <FilterSelect label="Country" value={filters.country} onChange={value => changeFilter('country',value)} options={[['all','All countries'],...snapshot.countryCoverage.map(country => [country.code,country.name])]} />
              <FilterSelect label="Affiliation" value={filters.affiliation} onChange={value => changeFilter('affiliation',value)} options={[['all','All affiliations'],['supported','Supported affiliation'],['unverified','Verify affiliation'],['former','Former DHL']]} />
              <FilterSelect label="Function" value={filters.role} onChange={value => changeFilter('role',value)} options={[['all','All functions'],...Array.from(new Map(snapshot.contacts.map(person => [person.routeKey,person.route])).entries()).sort((a,b)=>a[1].localeCompare(b[1]))]} />
            </div>
          </div>
          <div className="results-heading"><div><strong>{visible.length} {visible.length === 1 ? 'person' : 'people'}</strong><span>Suggested order</span></div><div>{hasFilters && <button className="plain" onClick={clear}>Reset filters <X size={12} /></button>}<span className="muted">{snapshot.meta.former} newer-employer records retained</span></div></div>
          <div className="directory-layout">
            <div className="people-list" aria-label="People">
              {visible.length ? visible.map(person => <button key={person.id} className={`person-row ${selected?.id === person.id ? 'selected' : ''}`} aria-label={`Open ${person.name}`} aria-pressed={selected?.id === person.id} onClick={() => openPerson(person.id)}>
                <span className="person-avatar">{initials(person.name)}</span><div className="person-row-content"><div className="person-topline"><strong>{person.name}</strong>{activity[person.id]?.pinned && <Bookmark size={12} aria-label="In your call list" />}{person.warm && <span className="subtle-tag">Existing relationship</span>}</div>
                  <div className="person-title">{person.title}</div><div className="person-affiliation"><span>{categories[person.category]}</span><span className="dot" /><span>{person.region}</span></div>
                  <p className="person-reason">{person.whyCall}</p><div className="person-footer"><AffiliationBadge value={person.affiliation} compact /><span>{person.evidenceGrade === 'sourced' ? 'Work context sourced' : 'Role-based angle'}{activity[person.id]?.status && activity[person.id].status !== 'not_started' ? ` · ${statusLabels[activity[person.id].status]}` : ''}</span></div>
                </div><ChevronRight className="row-arrow" size={14} /></button>) : <div className="empty-state"><Search size={16} /><h2>{view === 'list' ? 'No contacts in this call list' : 'No matching contacts'}</h2><p>{view === 'list' ? 'Open a contact and add them to your call list.' : 'Try another filter. An empty country result means a gap in the saved research.'}</p><button onClick={() => { clear(); setView('people'); }}>Show all people</button></div>}
            </div>
            {!mobile && <aside className="contact-detail" aria-label="Person snapshot">{detail || <div className="empty-state"><Users size={16} /><p>Choose a contact to see their snapshot.</p></div>}</aside>}
          </div>
        </section>
        <footer className="coverage-footer"><CircleHelp size={13} /><p>This is the saved research roster. Every-country and all-VP coverage remains incomplete. Hypotheses are discovery ideas, not verified responsibilities.</p><OutsideLink href={snapshot.meta.readmeUrl}>Research details</OutsideLink></footer>
      </>}
    </main>

    {mobile && <dialog className="person-dialog" ref={dialog} aria-label="Person snapshot" onCancel={() => setMobileOpen(false)} onClose={() => setMobileOpen(false)}>{detail}</dialog>}
    <dialog className="guide-dialog" ref={guideDialog} aria-labelledby="guide-title" onCancel={() => setShowGuide(false)} onClose={() => setShowGuide(false)}>
      <div className="dialog-heading"><h2 id="guide-title">About this workspace</h2><button className="icon-button" aria-label="Close guide" onClick={() => setShowGuide(false)}><X size={16} /></button></div>
      <p>Built for James from the 123-contact DHL roster and Vinnie’s November 2 call with Emtiaz Ahamed Emon, transcribed as “Iman.”</p>
      <dl className="definition-list"><dt>Affiliation supported</dt><dd>Saved dated evidence or a current public profile supports the employer. This does not establish budget or buying authority.</dd>
        <dt>Verify affiliation</dt><dd>The current role or employer needs confirmation. Check it before a DHL call.</dd><dt>Working hypothesis</dt><dd>A proposed conversation angle based on role, geography and Emon’s account. It is not a claim about the person’s current project.</dd></dl>
      <p>Nooks email and phone requests ran for all 123. Email values are unvalidated. Nooks did not expose phone results or person biographies; detailed notes use public sources and original calls.</p>
      <p>Saved call notes and follow-ups sync through this workspace. Changes are not written to CRM, and no outreach is sent.</p>
      <div className="source-links"><OutsideLink href={snapshot.meta.readmeUrl}>Source register</OutsideLink><OutsideLink href={snapshot.meta.granolaUrl}>Original Granola call</OutsideLink></div>
    </dialog>
    <div className={`toast ${toast ? 'visible' : ''}`} role="status" aria-live="polite">{toast && <CheckCheck size={14} />}{toast}</div>
  </div>;
}

function FilterSelect({ label, value, options, onChange }: { label: string; value: string; options: string[][]; onChange: (value: string) => void }) {
  return <label className="filter-select"><span className="sr-only">{label}</span><select aria-label={label} value={value} onChange={event => onChange(event.target.value)}>{options.map(([value,text]) => <option key={value} value={value}>{text}</option>)}</select></label>;
}

function Login({ mode, onSuccess }: { mode: string; onSuccess: () => Promise<void> }) {
  const [password,setPassword] = useState(''); const [error,setError] = useState(''); const [busy,setBusy] = useState(false);
  const submit = async (event: FormEvent) => { event.preventDefault(); setBusy(true); setError(''); try { await api('/api/login',{method:'POST',body:JSON.stringify({password})}); setPassword(''); await onSuccess(); } catch(error) { setError(error instanceof Error ? error.message : 'Could not sign in.'); } finally { setBusy(false); } };
  return <main className="login-page"><div className="login-card"><img className="login-logo" src="/brand/logo.svg" alt="Reducto" /><div className="eyebrow">James’s account workspace</div><h1>DHL contact map</h1><p>Know who to call, where they sit and how to start the conversation.</p>
    {mode === 'proxy' ? <div className="notice warning">Open this workspace through your team’s internal sign-in page.</div> : <form onSubmit={event => { void submit(event); }}><label htmlFor="password">Workspace password</label><input id="password" type="password" autoComplete="current-password" value={password} onChange={event=>setPassword(event.target.value)} required />
      {error && <p className="form-error" role="alert">{error}</p>}<button className="primary" disabled={busy}>{busy ? 'Signing in…' : 'Open workspace'}<ArrowRight size={14}/></button></form>}
    <span className="login-footnote">Private internal workspace</span></div></main>;
}

function ContactDetail({ person, draft, saved, dirty, saving, error, update, save, reload, copy, onClose }: {
  person: Contact; draft: Draft; saved?: Activity; dirty: boolean; saving: boolean; error: string;
  update: (patch: Partial<Draft>) => void; save: (overrides?: Partial<Draft>) => void; reload: () => void;
  copy: (text: string, message?: string) => Promise<void>; onClose?: () => void;
}) {
  const [evidenceOpen,setEvidenceOpen] = useState(false);
  useEffect(() => setEvidenceOpen(false), [person.id]);
  const brief = `${person.name}\n${person.title}\nOrganization: ${person.organization}\nAffiliation: ${person.affiliationLabel}\nWhy: ${person.whyCall}\nWorking hypothesis: ${person.hypothesis}\nAsk: ${person.discoveryQuestion}\nNext: ${person.nextAction}\nEvidence:\n${person.sources.map(source=>source.url).join('\n')}`;
  return <>
    <div className="detail-topline"><span>Person snapshot</span><div><button className="icon-button" aria-label="Copy person brief" onClick={() => { void copy(brief,'Person brief copied'); }}><Copy size={14} /></button>{onClose && <button className="icon-button" aria-label="Close snapshot" onClick={onClose}><X size={16} /></button>}</div></div>
    <div className="detail-body">
      <div className="detail-person"><span className="person-avatar large">{initials(person.name)}</span><div><h2>{person.name}</h2><p>{person.title}</p></div></div>
      <div className="detail-badges"><AffiliationBadge value={person.affiliation}/>{person.warm && <span className="badge">Existing relationship</span>}</div>
      <section className="organization-card"><h3><Building2 size={14} />Organization</h3><strong>{person.organization}</strong><div className="geo-line"><Globe2 size={13}/>{person.region}</div>
        {person.countries.length > 0 && <div className="geo-line"><MapPin size={13}/>{person.countries.map(country=>country.name).join(', ')}</div>}
        <p>{person.organizationNote}</p></section>
      <div className="route-ribbon"><span>{person.buyingRole}</span><span>{person.evidenceGrade === 'sourced' ? 'Sourced work context' : 'Role-based hypothesis'}</span></div>
      <section className="snapshot-section"><h3>Why reach out</h3><p>{person.whyCall}</p></section>
      <section className="snapshot-section hypothesis"><div className="section-title"><h3>Working hypothesis</h3><span>To test</span></div><p>{person.hypothesis}</p></section>
      <section className="snapshot-section"><h3>Ask this</h3><blockquote>{person.discoveryQuestion}</blockquote><button className="text-button" onClick={() => { void copy(person.discoveryQuestion,'Discovery question copied'); }}><Copy size={12}/>Copy question</button></section>
      <div className={`next-action ${person.affiliation !== 'supported' ? 'caution' : ''}`}><ArrowRight size={14}/><p>{person.nextAction}</p></div>
      <section className="channels"><h3>Contact route</h3><div><Phone size={14}/><span>Direct number needed</span></div><p>{person.phoneStatus}</p>
        {person.email ? <div className="email-row"><Mail size={14}/><span>{person.email}</span><button className="icon-button" aria-label="Copy email address" onClick={() => { void copy(person.email!,'Email copied. Address is unvalidated.'); }}><Copy size={13}/></button></div> : <p>No DHL email ready to use in this snapshot.</p>}
        {person.email && <small>Email is unvalidated. Confirm the person and mailbox before use.</small>}
        <div className="source-links">{person.linkedin && <OutsideLink href={person.linkedin}>View profile</OutsideLink>}{person.crmId && <button className="text-button" onClick={() => { void copy(person.crmId!,'CRM contact ID copied'); }}>Copy CRM ID<Copy size={12}/></button>}</div>
      </section>
      <section className="evidence-section"><button className="disclosure" aria-expanded={evidenceOpen} onClick={() => setEvidenceOpen(!evidenceOpen)}><span><FileText size={14}/>Evidence and verification</span><ChevronRight className={evidenceOpen ? 'rotate' : ''} size={14}/></button>
        {evidenceOpen && <div className="evidence-content"><p>{person.observedContext}</p><h4>Supported scope</h4><p>{person.supportedScope}</p><h4>Still to confirm</h4><ul>{person.verificationGaps.map((gap,index)=><li key={index}>{gap}</li>)}</ul>
          <p className="muted">Source date: {person.sourceDate || 'Not established'} · Checked {formatDate(person.checkedDate)}</p>
          {person.sources.map((source,index)=><OutsideLink key={source.url} href={source.url}>{source.kind} {index+1}</OutsideLink>)}
        </div>}
      </section>
      <section className="call-notes"><div className="section-title"><h3><ListTodo size={14}/>Your call plan</h3>{dirty && <span>Unsaved draft</span>}</div>
        <button className={draft.pinned ? 'secondary pinned' : 'secondary'} disabled={saving || person.affiliation === 'former'} onClick={() => save({pinned:!draft.pinned})}><Bookmark size={14}/>{draft.pinned ? 'Remove from call list' : 'Add to call list'}</button>
        <div className="plan-fields"><label>Call status<select aria-label="Call status" value={draft.status} onChange={event=>update({status:event.target.value as Draft['status']})}>{Object.entries(statusLabels).map(([value,label])=><option key={value} value={value}>{label}</option>)}</select></label>
          <label>Follow-up date<input aria-label="Follow-up date" type="date" value={draft.nextCall} onChange={event=>update({nextCall:event.target.value})}/></label></div>
        <label htmlFor="call-notes">Call notes</label><textarea id="call-notes" maxLength={10000} rows={4} value={draft.notes} placeholder="What did you learn? Who owns the next step?" onChange={event=>update({notes:event.target.value})}/>
        {error && <div className="form-error" role="alert"><p>{error}</p><button className="text-button" onClick={reload}>Reload saved version (replaces draft)</button></div>}
        <button className="primary save-button" disabled={saving || !dirty} onClick={() => save()}>{saving ? <LoaderCircle className="spin" size={14}/> : <Check size={14}/>} {saving ? 'Saving…' : 'Save call plan'}</button>
        <small>{saved ? `Saved ${formatDate(saved.updatedAt)} · ${saved.updatedBy}` : 'Saved notes sync across devices. No CRM writeback or outreach.'}</small>
      </section>
    </div>
  </>;
}

function Structure({ snapshot, openPerson, openCategory }: { snapshot: Snapshot; openPerson: (id: string) => void; openCategory: (org: string, role?: string) => void }) {
  const [image,setImage] = useState(2);
  const [country,setCountry] = useState('');
  const shot = snapshot.screenshots[image];
  const selectedCountry = snapshot.countryCoverage.find(item=>item.code===country);
  return <div className="structure-page"><section className="page-intro"><div><div className="eyebrow">DHL · Structure and buying paths</div><h1>One account. Different doors.</h1><p>A practical model from Emon’s call. Use it to find the right team and the first adopter.</p></div><OutsideLink className="secondary" href={snapshot.meta.callUrl}>Read the call<FileText size={14}/></OutsideLink></section>
    <HypothesisPanel callUrl={snapshot.meta.callUrl} diagramsUrl={snapshot.meta.diagramsUrl} explore={openCategory}/>
    <div className="structure-disclaimer"><CircleHelp size={15}/><p>Adviser-described relationships, not a verified reporting chart. GSC is a shared-service organization; GPAM is an application group within the DGF route.</p></div>
    <section className="structure-card"><div className="section-heading"><div><span className="eyebrow">Business divisions</span><h2>Start with the right organization</h2></div><span>Do not transfer approvals between divisions</span></div>
      <div className="division-grid"><button className="division selected-division" onClick={()=>openCategory('all')}><Building2 size={16}/><h3>DHL Global Forwarding</h3><p>Freight forwarding and the GPAM/iCAP route.</p><span>{snapshot.meta.total} saved contacts <ArrowRight size={13}/></span></button>
        <div className="division"><Building2 size={16}/><h3>DHL Supply Chain</h3><p>Separate DSC evaluation and stakeholders.</p><span>Outside this contact roster</span></div><div className="division"><Building2 size={16}/><h3>DHL Freight</h3><p>Separate business route. No assumed shared buyer.</p><span>Outside this contact roster</span></div></div>
    </section>
    <section className="structure-card"><div className="section-heading"><div><span className="eyebrow">How to build a conversation</span><h2>Connect three roles</h2></div><OutsideLink href={snapshot.meta.callUrl}>Call · 39:14–43:02</OutsideLink></div>
      <div className="buying-path"><button onClick={()=>openCategory('gpam')}><span className="step-label">01 · Application team</span><h3>GPAM / iCAP</h3><p>Assess or supply the application capability. Confirm actual membership and current scope.</p><span>{snapshot.meta.gpam} members and routes <ArrowRight size={13}/></span></button><div className="path-arrow"><ArrowRight size={16}/></div>
        <button onClick={()=>openCategory('all','customs')}><span className="step-label">02 · Operating sponsor</span><h3>Customs, finance, operations</h3><p>Own the business outcome. Discover the problem and the actual approval path.</p><span>Explore operating leaders <ArrowRight size={13}/></span></button><div className="path-arrow"><ArrowRight size={16}/></div>
        <button onClick={()=>openCategory('all','leadership')}><span className="step-label">03 · Country adopter</span><h3>Regional and country teams</h3><p>Validate local systems, requirements and willingness to adopt a global capability.</p><span>Explore local leadership <ArrowRight size={13}/></span></button></div>
      <button className="gsc-route" onClick={()=>openCategory('gsc')}><span><Users size={16}/><strong>Global Service Centers</strong></span><p>A separate shared-service route for processing, automation and implementation. Its relationship to a specific function must be confirmed.</p><span>{snapshot.meta.gsc} contacts <ArrowRight size={13}/></span></button>
    </section>
    <section className="principles-grid">{snapshot.principles.map(principle=><article key={principle.title}><h3>{principle.title}</h3><p>{principle.text}</p><OutsideLink href={snapshot.meta.callUrl}>Emon · {principle.timestamp}</OutsideLink></article>)}</section>
    <section className="structure-card"><div className="section-heading"><div><span className="eyebrow">Regional map</span><h2>Five regions, with gaps visible</h2></div><span>Post-split North America CIO unresolved</span></div>
      <div className="regional-grid">{snapshot.regionalCoverage.map(region=><article key={region.Region}><h3>{region.Region}</h3>{['CEO','CIO'].map(role=>{
        const text=region[role as 'CEO'|'CIO']; const name=text?.split(' — ')[0]; const person=snapshot.contacts.find(person=>person.name===name);
        return <div className="regional-role" key={role}><span>{role}</span>{person ? <button onClick={()=>openPerson(person.id)}>{person.name}<ArrowUpRight size={12}/></button> : <span className="muted">Unresolved</span>}</div>;
      })}</article>)}</div>
      <div className="country-lookup"><label htmlFor="coverage-country">Country coverage</label><select id="coverage-country" value={country} onChange={event=>setCountry(event.target.value)}><option value="">Choose a country or territory</option>{snapshot.countryCoverage.map(item=><option key={item.code} value={item.code}>{item.name}</option>)}</select>
        {selectedCountry && <div><strong>{selectedCountry.name}</strong><p>{selectedCountry.head || 'No currently supported country head in the saved research.'}</p><ul>{selectedCountry.gaps.map(gap=><li key={gap}>{gap}</li>)}</ul></div>}<small>The 250-jurisdiction checklist is a research universe, not a claim of separate DGF operations in every market.</small></div>
    </section>
    <section className="structure-card evidence-viewer"><div className="section-heading"><div><span className="eyebrow">Original call evidence</span><h2>See the sketch behind the model</h2></div><OutsideLink href={snapshot.meta.diagramsUrl}>Full screenshot map</OutsideLink></div>
      <div className="screenshot-tabs" role="group" aria-label="Call diagrams">{snapshot.screenshots.map((item,index)=><button key={item.file} className={image===index?'selected':''} aria-pressed={image===index} onClick={()=>setImage(index)}>{item.label}</button>)}</div>
      <figure><img src={`/api/evidence/${shot.file}`} alt={shot.alt} loading="lazy"/><figcaption>{shot.label} · Screenshot captured at {shot.timestamp}. Granola still, not a video recording.</figcaption></figure>
      <div className="call-excerpts">{snapshot.excerpts.map(excerpt=><details key={excerpt.id}><summary>{excerpt.timestamp} · {excerpt.label}</summary><blockquote>{excerpt.text}</blockquote><p>{excerpt.attribution}</p><OutsideLink href={excerpt.url}>Open transcript</OutsideLink></details>)}</div>
    </section>
  </div>;
}
