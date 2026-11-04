import type { ActivityMap, Contact, Filters, View } from './types.ts';

export const defaultFilters: Filters = { q: '', org: 'all', region: 'all', country: 'all', affiliation: 'all', role: 'all' };

export function normalize(value: string): string {
  return value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
}

export function filterContacts(contacts: Contact[], filters: Filters, activity: ActivityMap = {}, view: View = 'people'): Contact[] {
  const words = normalize(filters.q).trim().split(/\s+/).filter(Boolean);
  return contacts.filter(contact => {
    if (filters.org !== 'all' && contact.category !== filters.org) return false;
    if (filters.region !== 'all' && contact.region !== filters.region) return false;
    if (filters.country !== 'all' && !contact.countries.some(country => country.code === filters.country)) return false;
    if (filters.affiliation !== 'all' && contact.affiliation !== filters.affiliation) return false;
    if (filters.role !== 'all' && contact.routeKey !== filters.role) return false;
    const saved = activity[contact.id];
    if (view === 'list' && !(saved?.pinned || ['planned', 'follow_up'].includes(saved?.status))) return false;
    const haystack = normalize([contact.name, contact.title, contact.organization, contact.region,
      contact.route, ...contact.countries.map(country => country.name)].join(' '));
    return words.every(word => haystack.includes(word));
  }).sort((a, b) => a.suggestedOrder - b.suggestedOrder || a.name.localeCompare(b.name));
}

export function readLocation(search: string): { filters: Filters; view: View; selectedId: string } {
  const params = new URLSearchParams(search);
  const filters = { ...defaultFilters };
  for (const key of Object.keys(filters) as (keyof Filters)[]) {
    if (params.has(key)) filters[key] = params.get(key) || defaultFilters[key];
  }
  const view = params.get('view');
  return { filters, view: view === 'structure' || view === 'list' ? view : 'people', selectedId: params.get('contact') || '' };
}

export function makeSearch(filters: Filters, view: View, selectedId = ''): string {
  const params = new URLSearchParams();
  if (view !== 'people') params.set('view', view);
  for (const key of Object.keys(filters) as (keyof Filters)[]) {
    if (filters[key] !== defaultFilters[key]) params.set(key, filters[key]);
  }
  if (selectedId) params.set('contact', selectedId);
  const text = params.toString();
  return text ? `?${text}` : '';
}

export function csvCell(value: string): string {
  const safe = /^[=+@\-\t\r]/.test(value) ? `'${value}` : value;
  return `"${safe.replaceAll('"', '""')}"`;
}

export function exportContacts(contacts: Contact[]): string {
  const header = ['Name', 'Recorded title', 'Organization', 'Affiliation', 'Region', 'Countries', 'Why contact', 'Working hypothesis', 'Discovery question', 'Next action', 'Email (unvalidated)', 'Evidence links'];
  const rows = contacts.map(person => [person.name, person.title, person.organization, person.affiliationLabel,
    person.region, person.countries.map(country => country.name).join('; '), person.whyCall, person.hypothesis,
    person.discoveryQuestion, person.nextAction, person.email || '', person.sources.map(source => source.url).join('; ')]);
  return [header, ...rows].map(row => row.map(csvCell).join(',')).join('\r\n');
}
