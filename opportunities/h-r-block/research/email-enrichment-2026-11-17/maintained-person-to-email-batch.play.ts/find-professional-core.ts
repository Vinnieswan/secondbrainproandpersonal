/**
 * Finds independent professionals and small-business owners (doctors,
 * lawyers, advisors, contractors) and, with `get_email`, their work email.
 * Shared by `find-professional.play.ts` and `find-professional-batch.play.ts`.
 * Steps 1-3 always run; steps 4-6 only with `get_email`.
 *
 * Contact waterfalls assume one company domain per person. These people often
 * have several (a practice, a hospital, a university) and their mail domain
 * often differs from any website (mayoclinic.org staff use mayo.edu). So each
 * row:
 *
 *   1. person    Uses the supplied name; for a business, the officer on its
 *                state registration (OpenSOSData), else the owner named in
 *                search evidence.
 *   2. evidence  Searches the web, Google Maps (the address, and the person's
 *                own listing) and published addresses next to the name.
 *   3. read      A small model reads only that evidence and names the
 *                practice and the organizations the person works for now,
 *                each by a domain that appears in the evidence. An Exa
 *                answer, which brings its own sources, adds its domains.
 *   4. mail      Learns each organization's mail domain from addresses its
 *                staff publish.
 *   5. find      Tries a published address, then the name-and-domain waterfall
 *                and Datagma on up to three candidate domains, then common
 *                formats on the practice domain.
 *   6. confirm   An address counts only when it names the person, BounceBan
 *                calls it deliverable and not accept-all, and a made-up
 *                address on that domain bounces.
 *
 * The batch play adds a colleague pass (domains and address formats confirmed
 * for others at the same address) and both add an optional personal email.
 * Measured against surgeon-email v10 (Saf, 2026-10-26), which this generalizes.
 */
import type { DeeplinePlayRuntimeContext } from 'deepline';

type AnyRecord = Record<string, unknown>;
type Ctx = DeeplinePlayRuntimeContext;

export type ProfessionalEmailInput = AnyRecord & {
  name?: string;
  first_name?: string;
  last_name?: string;
  profession?: string;
  business_name?: string;
  domain?: string;
  address?: string;
  city?: string;
  state?: string;
  postal_code?: string;
  personal_email?: 'fallback' | 'never';
  /** Also find the work email (steps 4-6). Off by default. */
  get_email?: boolean | string;
};

export type EmailStatus =
  | 'confirmed'
  | 'unverifiable'
  | 'not_found'
  | 'not_requested';

export type ProfessionalEmailResult = {
  email: string | null;
  email_status: EmailStatus;
  email_source: string | null;
  /** An address that passed every check but names the person only by first name or initials. */
  review_email: string | null;
  personal_email: string | null;
  person_name: string | null;
  practice_name: string | null;
  practice_domain: string | null;
  miss_reason:
    | 'missing_name'
    | 'owner_not_found'
    | 'no_candidate_domain'
    | 'no_confirmed_email'
    | null;
  attempts: AnyRecord;
};

export const DEFAULT_COLUMNS = {
  name: 'NAME',
  first_name: 'FIRST_NAME',
  last_name: 'LAST_NAME',
  profession: 'PROFESSION',
  business_name: 'BUSINESS_NAME',
  domain: 'DOMAIN',
  address: 'ADDRESS',
  city: 'CITY',
  state: 'STATE',
  postal_code: 'POSTAL_CODE',
} as const satisfies Record<string, string>;

const AGENT_MODEL = 'anthropic/claude-haiku-5.5';
const MAX_DOMAINS = 5;

// ---------------------------------------------------------------- text ----

export function text(value: unknown): string {
  return typeof value === 'string'
    ? value.trim()
    : value == null
      ? ''
      : String(value).trim();
}

function unique(values: string[]): string[] {
  const out: string[] = [];
  for (const value of values) if (!out.includes(value)) out.push(value);
  return out;
}

function record(value: unknown): AnyRecord {
  return value !== null && typeof value === 'object' && !Array.isArray(value)
    ? (value as AnyRecord)
    : {};
}

function list(value: unknown): AnyRecord[] {
  return Array.isArray(value) ? value.map(record) : [];
}

export function letters(value: string): string {
  return value
    .normalize('NFD')
    .toLowerCase()
    .replace(/[^a-z]/g, '');
}

function titleCase(value: string): string {
  return value
    .toLowerCase()
    .split('-')
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join('-');
}

/** A child play's output, whether returned bare or under `output`. */
function childOutput(value: unknown): AnyRecord {
  const result = record(value);
  return 'output' in result ? record(result.output) : result;
}

function rawOf(execution: unknown): AnyRecord {
  const response = record(record(execution).toolResponse);
  const raw = record(response.rawV2 ?? response.raw);
  return 'data' in raw && record(raw.data) !== raw
    ? { ...raw, ...record(raw.data) }
    : raw;
}

// Credentials and honorifics that registries and directories attach to names.
const NAME_AFFIXES =
  /^(dr|mr|mrs|ms|md|do|dds|dmd|phd|mph|ma|jd|esq|cpa|cfp|chfc|clu|rn|np|pa|pac|facs|facog|faap|mba|jr|sr|ii|iii|iv)$/i;

// A registry "name" that is really an organization (an NPI type-2 record).
const ORGANIZATION_NAME =
  /\b(llc|l\.l\.c|inc|corp|corporation|company|p\.?l\.?l\.?c|p\.?c|associates|services|group|partners|center|clinic|systems|hospital)\b/i;

/** First and last name from explicit fields, else from a full name. */
export function professionalName(input: AnyRecord): {
  first_name: string;
  last_name: string;
} {
  const first = text(input.first_name);
  const last = text(input.last_name);
  if (first && last) return { first_name: first, last_name: last };
  if (ORGANIZATION_NAME.test(text(input.name))) {
    return { first_name: '', last_name: '' };
  }
  // "KELLY HELMS, M.D." → Kelly Helms; "Dr. Javier F. Magrina" → Javier Magrina;
  // "MAGRINA, JAVIER F" (registry order) → Javier Magrina.
  const [beforeComma = '', afterComma = ''] = text(input.name).split(',');
  const afterWords = afterComma
    .split(/\s+/)
    .map((word) => word.replace(/[.-]/g, ''))
    .filter(Boolean);
  const surnameFirst =
    afterWords.length > 0 &&
    !afterWords.every((word) => NAME_AFFIXES.test(word)) &&
    beforeComma.trim().split(/\s+/).length === 1;
  const words = (surnameFirst ? `${afterComma} ${beforeComma}` : beforeComma)
    .split(/\s+/)
    .map((word) => word.replace(/\.+$/, ''))
    .filter(Boolean);
  // Strip affixes only from the ends and only while two words remain, so
  // surnames that look like credentials survive ("John Ma", "Jane Do MD").
  const isAffix = (word: string) =>
    NAME_AFFIXES.test(word.replace(/[.-]/g, ''));
  let start = 0;
  let end = words.length - 1;
  while (end - start > 1 && isAffix(words[start]!)) start += 1;
  while (end - start > 1 && isAffix(words[end]!)) end -= 1;
  if (end - start < 1) return { first_name: '', last_name: '' };
  return {
    first_name: titleCase(words[start]!),
    last_name: titleCase(words[end]!),
  };
}

// -------------------------------------------------------------- domains ----

export function bareDomain(value: unknown): string {
  return text(value)
    .toLowerCase()
    .replace(/^[a-z][a-z0-9+.-]*:\/\//, '')
    .replace(/^www\./, '')
    .split(/[/?#:]/)[0]!
    .replace(/^[.-]+|[.-]+$/g, '');
}

/**
 * The registrable domain: `doctors.intermountainhealth.org` mails from
 * `intermountainhealth.org`. ponytail: a two-letter country TLD with a short
 * second label (`co.uk`) keeps three labels; use a public-suffix list if other
 * suffixes matter.
 */
export function siteDomain(domain: string): string {
  const labels = domain.split('.');
  const keep =
    labels.length >= 3 &&
    labels[labels.length - 1]!.length === 2 &&
    labels[labels.length - 2]!.length <= 3
      ? 3
      : 2;
  return labels.slice(-keep).join('.');
}

// Directories, publishers, booking vendors and social sites list people but
// receive none of their mail.
const NOT_AN_EMPLOYER =
  /(healthgrades|vitals|yelp|doximity|npino|npidb|npiprofile|hipaaspace|kyruus|zocdoc|webmd|sharecare|ratemds|castleconnolly|caredash|healthline|medicalnewstoday|everydayhealth|survivornet|usnews|wellness\.com|md\.com|mapquest|yellowpages|bbb\.org|angi\.com|homeadvisor|thumbtack|nextdoor|buildzoom|houzz|porch\.com|avvo|justia|martindale|lawyers\.com|superlawyers|findlaw|brokercheck|adviserinfo|finra|smartasset|wealthminder|facebook|instagram|twitter|x\.com|linkedin|youtube|wikipedia|google\.|bing\.|yahoo\.|opentable|doordash|ubereats|grubhub|squareup|square\.site|toasttab|calendly|pubmed|ncbi|nih\.gov|researchgate|semanticscholar|sciencedirect|springer|wiley|elsevier|doi\.org|europepmc|dr-leonardo|weence|myfloridalicense|sunbiz|opencorporates|bizapedia|corporationwiki|buzzfile|zoominfo|rocketreach|signalhire|apollo\.io|spokeo|whitepages|thatsthem|anywho)/i;

const WEBMAIL =
  /^(gmail|googlemail|yahoo|ymail|hotmail|outlook|live|msn|aol|icloud|me|mac|proton|protonmail|gmx|mail|comcast|att|verizon|sbcglobal|cox|windstream|charter|earthlink|bellsouth)\./i;

export function isEmployerDomain(domain: string): boolean {
  return (
    /^[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(domain) &&
    !NOT_AN_EMPLOYER.test(domain) &&
    !WEBMAIL.test(domain)
  );
}

/**
 * Where a scheduling or tracking link really points. Kyruus links carry it as
 * base64 JSON in `data` (`{"url":"https://www.honorhealth.com/…"}`); others in
 * a `url`, `u` or `q` parameter.
 */
export function unwrapLink(link: unknown): string {
  const raw = text(link);
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    return raw;
  }
  for (const key of ['url', 'u', 'q']) {
    const value = url.searchParams.get(key);
    if (value && /^https?:\/\//i.test(value)) return value;
  }
  const data = url.searchParams.get('data');
  if (data) {
    try {
      const decoded = record(JSON.parse(atob(data)));
      if (/^https?:\/\//i.test(text(decoded.url))) return text(decoded.url);
    } catch {
      // Not base64 JSON: keep the link itself.
    }
  }
  return raw;
}

// ---------------------------------------------------------------- emails ----

const EMAIL = /[a-z0-9][a-z0-9._%+-]*@[a-z0-9-]+(?:\.[a-z0-9-]+)+/gi;

export function emailsIn(value: string): string[] {
  const found: string[] = [];
  for (const match of value.match(EMAIL) ?? []) {
    const email = match.toLowerCase().replace(/\.$/, '');
    if (!found.includes(email)) found.push(email);
  }
  return found;
}

export type NameMatch = 'surname' | 'weak' | null;

/**
 * Whether an address's local part names this person. `surname`: it holds the
 * surname (or its first five letters, for long ones). `weak`: it is only the
 * first name or the initials (`philipp@`, `hd@`), which a different person at
 * a large organization can share (`aa@bannerhealth.com`).
 */
export function nameMatch(
  email: string,
  firstName: string,
  lastName: string,
): NameMatch {
  // Agent codes (`lynda.lenz.gt4x@`) and trailing digits (`ajc3@`) are not
  // part of the name.
  const parts = (email.split('@')[0] ?? '')
    .toLowerCase()
    .split(/[._-]+/)
    .map((part) => part.replace(/\d+$/, ''))
    .filter((part) => part && !/\d/.test(part));
  // State Farm agents use first.last.<code> (`alex.anneker.vadygn@`): with
  // three or more parts the first two are tried on their own as well.
  const candidates = [letters(parts.join(''))];
  if (parts.length >= 3) candidates.push(letters(parts.slice(0, 2).join('')));
  const local = candidates[0]!;
  const first = letters(firstName);
  const last = letters(lastName);
  if (!local || last.length < 2 || !first) return null;
  // What may sit beside the surname: nothing, the first initial (with a middle
  // initial), the first name, or a short form of it (`alex` for Alexander).
  // Another first name (`mary.smith@` for John Smith) does not name him.
  const firstPart = (part: string) =>
    part === '' ||
    part === first[0] ||
    (part.length === 2 && part[0] === first[0]) ||
    (part.length >= 3 && first.startsWith(part)) ||
    // The first name with a middle initial (`john.a.smith@`).
    (part.length === first.length + 1 && part.startsWith(first));
  const surnames = [last];
  for (const piece of lastName.split(/[\s-]+/).map(letters)) {
    if (piece.length >= 3 && !surnames.includes(piece)) surnames.push(piece);
  }
  for (const candidate of candidates) {
    for (const surname of surnames) {
      if (surname.length < 2) continue;
      if (
        candidate.endsWith(surname) &&
        firstPart(candidate.slice(0, -surname.length))
      ) {
        return 'surname';
      }
      if (
        candidate.startsWith(surname) &&
        firstPart(candidate.slice(surname.length))
      ) {
        return 'surname';
      }
    }
  }
  // The first name, or a short form of it (`steve@` for Steven), alone or
  // with the surname initial.
  const short = local.endsWith(last[0]!) ? local.slice(0, -1) : local;
  if (
    first.length >= 3 &&
    [local, short].some((part) => part.length >= 3 && first.startsWith(part))
  ) {
    return 'weak';
  }
  if (local === `${first[0]}${last[0]}` || local === `${last[0]}${first[0]}`) {
    return 'weak';
  }
  // First, middle and last initials, as small firms use (`amd@`, `ajc3@`).
  if (local.length === 3 && local[0] === first[0] && local[2] === last[0]) {
    return 'weak';
  }
  return null;
}

const GENERIC_WORDS = new Set([
  'health',
  'healthcare',
  'medical',
  'medicine',
  'center',
  'centers',
  'cancer',
  'care',
  'clinic',
  'clinics',
  'group',
  'hospital',
  'university',
  'associates',
  'practice',
  'services',
  'service',
  'system',
  'physicians',
  'surgery',
  'law',
  'legal',
  'firm',
  'office',
  'offices',
  'partners',
  'company',
  'wealth',
  'financial',
  'management',
  'advisors',
  'advisory',
  'capital',
  'insurance',
  'agency',
  'plumbing',
  'roofing',
  'heating',
  'cooling',
  'electric',
  'construction',
  'contractors',
  'llc',
  'inc',
  'corp',
  'pllc',
  'with',
  'and',
  'the',
]);

/** Distinctive words of a business name, for matching it to a domain. */
export function nameTokens(
  ...names: Array<string | null | undefined>
): string[] {
  const tokens: string[] = [];
  for (const name of names) {
    for (const word of text(name)
      .toLowerCase()
      .split(/[^a-z]+/)) {
      if (
        word.length >= 3 &&
        !GENERIC_WORDS.has(word) &&
        !tokens.includes(word)
      ) {
        tokens.push(word);
      }
    }
  }
  return tokens;
}

/**
 * The firm's own domain: its name shares a distinctive word with the business.
 * ponytail: a large system named as the business ("Banner …") also matches,
 * so a weak match there is trusted; add an organization-size signal if that
 * produces wrong addresses.
 */
export function isFirmDomain(domain: string, businessName: string): boolean {
  const stem = domain.split('.')[0] ?? '';
  return nameTokens(businessName).some((token) => stem.includes(token));
}

// ------------------------------------------------------------- evidence ----

type Evidence = {
  web: AnyRecord;
  firm: AnyRecord;
  maps_at_address: AnyRecord;
  maps_listing: AnyRecord;
  published: AnyRecord;
};

function trimWeb(raw: AnyRecord): AnyRecord {
  const graph = record(raw.knowledgeGraph);
  return {
    knowledgeGraph: raw.knowledgeGraph
      ? {
          title: graph.title,
          website: graph.website,
          description: graph.description,
        }
      : null,
    organic: list(raw.organic)
      .slice(0, 10)
      .map((o) => ({ title: o.title, link: o.link, snippet: o.snippet })),
  };
}

function trimMaps(raw: AnyRecord): AnyRecord {
  return {
    places: list(raw.places)
      .slice(0, 8)
      .map((p) => ({
        title: p.title,
        address: p.address,
        website:
          unwrapLink(p.website) ||
          unwrapLink(Array.isArray(p.bookingLinks) ? p.bookingLinks[0] : ''),
        category: p.category ?? p.type,
      })),
  };
}

/** Every registrable domain linked from, or mailed to, in the evidence. */
export function evidenceDomains(...blocks: AnyRecord[]): string[] {
  const domains: string[] = [];
  const add = (domain: string) => {
    const site = domain ? siteDomain(domain) : '';
    if (site && isEmployerDomain(site) && !domains.includes(site))
      domains.push(site);
  };
  for (const block of blocks) {
    add(bareDomain(record(block.knowledgeGraph).website));
    for (const o of list(block.organic)) {
      add(bareDomain(o.link));
      for (const email of emailsIn(`${text(o.title)} ${text(o.snippet)}`)) {
        add(email.split('@')[1] ?? '');
      }
    }
    for (const p of list(block.places)) add(bareDomain(p.website));
  }
  return domains;
}

/** Addresses published in the evidence that name this person. */
function publishedAddresses(
  evidence: Evidence,
  firstName: string,
  lastName: string,
): Array<{ email: string; context: string }> {
  const found: Array<{ email: string; context: string }> = [];
  for (const block of [evidence.published, evidence.web]) {
    for (const o of list(block.organic)) {
      const context = `${text(o.title)} ${text(o.snippet)}`;
      for (const email of emailsIn(context)) {
        if (
          isEmployerDomain(email.split('@')[1] ?? '') &&
          nameMatch(email, firstName, lastName) === 'surname' &&
          !found.some((f) => f.email === email)
        ) {
          found.push({ email, context: context.toLowerCase() });
        }
      }
    }
  }
  return found;
}

// ------------------------------------------------------------- location ----

const STATE_NAMES: Record<string, string> = {
  AL: 'alabama',
  AK: 'alaska',
  AZ: 'arizona',
  AR: 'arkansas',
  CA: 'california',
  CO: 'colorado',
  CT: 'connecticut',
  DE: 'delaware',
  FL: 'florida',
  GA: 'georgia',
  HI: 'hawaii',
  ID: 'idaho',
  IL: 'illinois',
  IN: 'indiana',
  IA: 'iowa',
  KS: 'kansas',
  KY: 'kentucky',
  LA: 'louisiana',
  ME: 'maine',
  MD: 'maryland',
  MA: 'massachusetts',
  MI: 'michigan',
  MN: 'minnesota',
  MS: 'mississippi',
  MO: 'missouri',
  MT: 'montana',
  NE: 'nebraska',
  NV: 'nevada',
  NH: 'new hampshire',
  NJ: 'new jersey',
  NM: 'new mexico',
  NY: 'new york',
  NC: 'north carolina',
  ND: 'north dakota',
  OH: 'ohio',
  OK: 'oklahoma',
  OR: 'oregon',
  PA: 'pennsylvania',
  RI: 'rhode island',
  SC: 'south carolina',
  SD: 'south dakota',
  TN: 'tennessee',
  TX: 'texas',
  UT: 'utah',
  VT: 'vermont',
  VA: 'virginia',
  WA: 'washington',
  WV: 'west virginia',
  WI: 'wisconsin',
  WY: 'wyoming',
  DC: 'district of columbia',
};

/**
 * Words that place evidence in the person's area: their city, state (name and
 * ", ST") and ZIP, from the input or, when it has only a ZIP, from the Maps
 * listing at that ZIP.
 */
export function locationTokens(
  input: AnyRecord,
  ...maps: AnyRecord[]
): string[] {
  let city = text(input.city).toLowerCase();
  let state = text(input.state).toUpperCase();
  const zip = text(input.postal_code).slice(0, 5);
  for (const block of maps) {
    for (const place of list(block.places)) {
      const m = text(place.address).match(
        /,\s*([^,]+),\s*([A-Z]{2})\s+(\d{5})/,
      );
      if (m && (!zip || m[3] === zip)) {
        city = city || m[1]!.toLowerCase();
        state = state || m[2]!;
      }
    }
  }
  const tokens = [
    city,
    zip,
    STATE_NAMES[state] ?? '',
    state ? `, ${state.toLowerCase()}` : '',
  ];
  return tokens.filter((t) => t.length >= 3);
}

/**
 * Organization domains whose own evidence mentions the person's area. A
 * same-named doctor elsewhere (c.lewis@wustl.edu for a Tucson surgeon) has
 * evidence too, but in another city. With no location known, all are kept.
 */
export function locatedDomains(
  domains: string[],
  tokens: string[],
  ...blocks: AnyRecord[]
): string[] {
  if (tokens.length === 0) return domains;
  const items: Array<{ domain: string; body: string }> = [];
  for (const block of blocks) {
    for (const o of list(block.organic)) {
      items.push({
        domain: siteDomain(bareDomain(o.link)),
        body: `${text(o.title)} ${text(o.snippet)}`.toLowerCase(),
      });
    }
    for (const p of list(block.places)) {
      items.push({
        domain: siteDomain(bareDomain(p.website)),
        body: `${text(p.title)} ${text(p.address)}`.toLowerCase(),
      });
    }
  }
  return domains.filter((domain) =>
    items.some(
      (item) =>
        (item.domain === domain || item.body.includes(`@${domain}`)) &&
        tokens.some((token) => item.body.includes(token)),
    ),
  );
}

// ------------------------------------------------------------- the read ----

const EXA_SCHEMA = {
  type: 'object',
  properties: {
    organization_domains: { type: 'array', items: { type: 'string' } },
    email: { type: 'string' },
  },
  required: ['organization_domains'],
};

const READ_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  properties: {
    first_name: {
      type: 'string',
      description:
        "The person's first name as published (the input may list names surname first).",
    },
    last_name: {
      type: 'string',
      description: "The person's full surname as published.",
    },
    practice_name: { type: ['string', 'null'] },
    practice_domain: {
      type: ['string', 'null'],
      description:
        "Domain of the practice or business's own website, exactly as it appears in the evidence.",
    },
    organization_domains: {
      type: 'array',
      items: { type: 'string' },
      description:
        'Domains, present in the evidence, of organizations this person currently works for (practice, firm, hospital, health system, university, parent company), most likely first. At most 4.',
    },
  },
  required: [
    'first_name',
    'last_name',
    'practice_name',
    'practice_domain',
    'organization_domains',
  ],
} as const;

/**
 * The model reads only the collected evidence; domains it names are kept only
 * when they appear in that evidence, so it cannot invent an employer.
 */
async function readEvidence(
  ctx: Ctx,
  who: string,
  input: ProfessionalEmailInput,
  evidence: Evidence,
): Promise<AnyRecord> {
  const place = [input.address, input.city, input.state, input.postal_code]
    .map(text)
    .filter(Boolean)
    .join(', ');
  const prompt = [
    'Identify where this person works now, using ONLY the evidence below. Do not use prior knowledge.',
    '',
    `PERSON (registry spelling; name order may be surname first): ${who}`,
    text(input.profession) ? `PROFESSION: ${text(input.profession)}` : '',
    text(input.business_name) ? `BUSINESS: ${text(input.business_name)}` : '',
    place ? `LOCATION: ${place}` : '',
    '',
    'EVIDENCE:',
    JSON.stringify(evidence),
    '',
    'Rules:',
    '- Tie each organization to this person by name, not merely to a business at the same address. A same-name person in another city is a different person.',
    '- Directory listings are valid evidence of where the person works and of the website they list, but never give a directory, publisher or social site as a domain.',
    '- Publications and old pages can name past employers; prefer evidence that matches the location.',
    '- Every domain must appear in the evidence as a link, listed website or email address. Null or an empty list is better than a guess.',
  ]
    .filter((line) => line !== '')
    .join('\n');
  const execution = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'evidence_read',
    tool: 'deeplineagent',
    input: {
      model: AGENT_MODEL,
      prompt,
      jsonSchema: READ_SCHEMA,
      maxToolCalls: 0,
    },
    description: `Read where ${who} works from the evidence.`,
  });
  return record(rawOf(execution).extracted_json);
}

// ------------------------------------------------------------- resolve ----

export type ResolvedPerson = {
  first_name: string;
  last_name: string;
  person_name: string | null;
  business_name: string | null;
  practice_name: string | null;
  practice_domain: string | null;
  /** Ordered candidate domains to search, the practice's own first. */
  candidate_domains: string[];
  /** Organization domains a staff-address search may map to a mail domain. */
  organizations: string[];
  published: string[];
  street_key: string;
  miss_reason: ProfessionalEmailResult['miss_reason'];
  attempts: AnyRecord;
};

const OWNER_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  properties: {
    first_name: { type: ['string', 'null'] },
    last_name: { type: ['string', 'null'] },
    evidence: {
      type: 'string',
      description: 'The page or listing that names this person as owner.',
    },
  },
  required: ['first_name', 'last_name', 'evidence'],
} as const;

/**
 * The owner of a business, named in search evidence (license records, BBB,
 * filings, the business's own site), for rows that give only a business.
 * State-filing lookups were tried first: Enformion business search costs 3.5
 * credits a result and found 10 of 26 keyed Florida contractors.
 */
/** Names and roles of the people on a state filing, from GovFiles. */
export function registryParties(raw: AnyRecord): string[] {
  const parties: string[] = [];
  const visit = (value: unknown, depth: number) => {
    if (depth > 6 || parties.length >= 12) return;
    if (Array.isArray(value)) {
      for (const item of value) visit(item, depth + 1);
      return;
    }
    const node = record(value);
    const name = text(node.name);
    const role = text(node.role ?? node.position ?? node.title ?? node.type);
    if (name && role && !parties.includes(`${name} (${role})`)) {
      parties.push(`${name} (${role})`);
    }
    for (const key in node) {
      const child = node[key];
      if (child !== null && typeof child === 'object') visit(child, depth + 1);
    }
  };
  visit(raw, 0);
  return parties;
}

async function ownerFromEvidence(
  ctx: Ctx,
  business: string,
  input: ProfessionalEmailInput,
): Promise<{
  name: string | null;
  domain: string | null;
  evidence: AnyRecord;
}> {
  const locality = [input.city, input.state]
    .map(text)
    .filter(Boolean)
    .join(' ');
  const state = text(input.state).toLowerCase();
  const [web, listing, exa, registry] = await Promise.all([
    ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'owner_web',
        tool: 'serper_google_search',
        input: {
          query: `"${business}" owner ${locality}`.trim(),
          num: 10,
          gl: 'us',
        },
        description: `Who owns ${business}.`,
      })
      .then((r) => trimWeb(rawOf(r))),
    ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'owner_maps',
        tool: 'serper_google_maps_search',
        input: { query: `${business} ${locality}`.trim() },
        description: `Google Maps listing for ${business}.`,
      })
      .then((r) => trimMaps(rawOf(r))),
    ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'owner_exa',
        tool: 'exa_answer',
        input: {
          query: `Who owns ${business}${locality ? ` in ${locality}` : ''}? Give the owner's full name and the business website domain.`,
        },
        description: `Exa answer: who owns ${business}.`,
      })
      .then((r) => record(rawOf(r)).answer ?? null),
    // The state filing's parties (officers, members, registered agent).
    // OpenSOSData names officers too but timed out under batch load (0.8 rps).
    /^[a-z]{2}$/.test(state)
      ? ctx.tools
          .execute({
            staleAfterSeconds: 0,
            id: 'owner_registry',
            tool: 'govfiles_search_companies_v2',
            input: {
              q: business,
              jurisdictions: `us_${state}`,
              status: 'any',
              order_by: 'relevance',
              limit: 1,
            },
            description: `State filing for ${business}.`,
          })
          .then((r) => registryParties(rawOf(r)))
      : Promise.resolve([]),
  ]);
  const evidence = {
    web,
    maps: listing,
    exa_answer: exa,
    state_filing: registry,
  };
  const prompt = [
    'Name the owner (or principal, president, managing member) of this business, using ONLY the evidence below. Do not use prior knowledge.',
    `BUSINESS: ${business}`,
    locality ? `LOCATION: ${locality}` : '',
    text(input.profession) ? `TRADE: ${text(input.profession)}` : '',
    '',
    'EVIDENCE:',
    JSON.stringify(evidence),
    '',
    'Rules: the person must be named as owner or principal of this business at this location, not an employee, registered agent or a same-name business elsewhere. A state filing officer or member counts as evidence of ownership. Registries often print names surname first ("AYALA ELIAS" is Elias Ayala). Null names are better than a guess.',
  ]
    .filter((line) => line !== '')
    .join('\n');
  const read = record(
    rawOf(
      await ctx.tools.execute({
        staleAfterSeconds: 0,
        id: 'owner_read',
        tool: 'deeplineagent',
        input: {
          model: AGENT_MODEL,
          prompt,
          jsonSchema: OWNER_SCHEMA,
          maxToolCalls: 0,
        },
        description: `Read who owns ${business} from the evidence.`,
      }),
    ).extracted_json,
  );
  const name = [text(read.first_name), text(read.last_name)]
    .filter(Boolean)
    .join(' ');
  return {
    name: text(read.first_name) && text(read.last_name) ? name : null,
    // The business's own website, from its Maps listing.
    // Only when its name matches the business: a listing can link anything.
    domain: (() => {
      const site = evidenceDomains(listing)[0];
      return site && isFirmDomain(site, business) ? site : null;
    })(),
    evidence: read,
  };
}

export function streetKey(address: unknown, postalCode: unknown): string {
  // Without a ZIP, "100 MAIN" in two cities would look like one building.
  if (!text(postalCode)) return '';
  const street = text(address)
    .toUpperCase()
    .replace(/(\bSTE\b|\bSUITE\b|\bUNIT\b|\bBLDG\b|#).*$/, '')
    .replace(/[^A-Z0-9 ]/g, ' ')
    .replace(
      /\b(RD|ROAD|ST|STREET|AVE|AVENUE|BLVD|DR|DRIVE|LN|LANE|PL|PLACE|PLZ|PLAZA|WAY|PKWY)\b/g,
      ' ',
    )
    .replace(/\s+/g, ' ')
    .trim();
  return street ? `${street} ${text(postalCode)}` : '';
}

export async function resolvePerson(
  ctx: Ctx,
  input: ProfessionalEmailInput,
): Promise<ResolvedPerson> {
  const business = text(input.business_name);
  const state = text(input.state);
  const attempts: AnyRecord = {};
  let names = professionalName(input);
  let personName: string | null = null;
  let businessDomain: string | null = null;
  const base = {
    person_name: null,
    business_name: business || null,
    practice_name: business || null,
    practice_domain: null,
    candidate_domains: [],
    organizations: [],
    published: [],
    street_key: streetKey(input.address, input.postal_code),
    attempts,
  };
  if ((!names.first_name || !names.last_name) && business) {
    const owner = await ownerFromEvidence(ctx, business, input);
    personName = owner.name;
    businessDomain = owner.domain;
    attempts.owner = owner.evidence;
    if (!personName) {
      return { ...base, ...names, miss_reason: 'owner_not_found' };
    }
    names = professionalName({ name: personName });
  }
  if (!names.first_name || !names.last_name) {
    return { ...base, ...names, miss_reason: 'missing_name' };
  }
  const who =
    personName ??
    (text(input.name) || `${names.first_name} ${names.last_name}`);
  const full = `${names.first_name} ${names.last_name}`;
  const profession = text(input.profession);
  const locality = text(input.city) || text(input.postal_code) || state;
  const address = [input.address, input.city, input.state, input.postal_code]
    .map(text)
    .filter(Boolean)
    .join(' ');

  // The four searches are independent; run them together.
  const webQuery = [`"${full}"`, profession, business, locality]
    .filter(Boolean)
    .join(' ');
  const addressQuery = address || `${business} ${locality}`;
  const listingQuery = [full, address || locality].filter(Boolean).join(' ');
  // The searches are independent; run them together. Papers print the
  // author's address after "Electronic address"; pages print "email".
  // The firm's own site rarely ranks for the person's name; search it too.
  const firmQuery = business ? `"${business}" ${locality}`.trim() : '';
  const exaQuestion = `Where does ${who}${profession ? `, ${profession},` : ''}${address ? ` (at ${address})` : locality ? ` in ${locality}` : ''} work now? Give the website domain of each organization they currently work for, and their published work email if any.`;
  const [web, firm, mapsAtAddress, mapsListing, author, contact, exa] =
    await Promise.all([
      ctx.tools
        .execute({
          staleAfterSeconds: 0,
          id: 'evidence_web',
          tool: 'serper_google_search',
          input: { query: webQuery, num: 10, gl: 'us' },
          description: `Web search for where ${full} works.`,
        })
        .then((r) => trimWeb(rawOf(r))),
      firmQuery
        ? ctx.tools
            .execute({
              staleAfterSeconds: 0,
              id: 'evidence_firm',
              tool: 'serper_google_search',
              input: { query: firmQuery, num: 10, gl: 'us' },
              description: `Website of ${business}.`,
            })
            .then((r) => trimWeb(rawOf(r)))
        : Promise.resolve({}),
      address || business
        ? ctx.tools
            .execute({
              staleAfterSeconds: 0,
              id: 'evidence_maps_address',
              tool: 'serper_google_maps_search',
              input: { query: addressQuery },
              description: 'Businesses at the address.',
            })
            .then((r) => trimMaps(rawOf(r)))
        : Promise.resolve({}),
      ctx.tools
        .execute({
          staleAfterSeconds: 0,
          id: 'evidence_maps_listing',
          tool: 'serper_google_maps_search',
          input: { query: listingQuery },
          description: `Google Maps listing for ${full}.`,
        })
        .then((r) => trimMaps(rawOf(r))),
      ctx.tools
        .execute({
          staleAfterSeconds: 0,
          id: 'evidence_published_author',
          tool: 'serper_google_search',
          input: { query: `"${full}" "Electronic address"`, num: 10, gl: 'us' },
          description: 'Published author addresses.',
        })
        .then((r) => trimWeb(rawOf(r))),
      ctx.tools
        .execute({
          staleAfterSeconds: 0,
          id: 'evidence_published_email',
          tool: 'serper_google_search',
          input: {
            query: `"${full}" ${profession || business} email`.trim(),
            num: 10,
            gl: 'us',
          },
          description: 'Published contact addresses.',
        })
        .then((r) => trimWeb(rawOf(r))),
      // A second, independent reader with its own sources: it found Creighton
      // (johnfarley@creighton.edu) and arizonaccc.com where snippets did not.
      ctx.tools
        .execute({
          staleAfterSeconds: 0,
          id: 'evidence_exa',
          tool: 'exa_answer',
          input: { query: exaQuestion, outputSchema: EXA_SCHEMA },
          description: `Exa answer: where ${full} works.`,
        })
        .then((r) => record(record(rawOf(r)).answer)),
    ]);
  const published = {
    organic: [...list(author.organic), ...list(contact.organic)],
  };
  const evidence: Evidence = {
    web,
    firm,
    maps_at_address: mapsAtAddress,
    maps_listing: mapsListing,
    published,
  };
  const seen = evidenceDomains(
    web,
    firm,
    mapsAtAddress,
    mapsListing,
    published,
  );
  const read = await readEvidence(ctx, who, input, evidence);
  attempts.evidence_read = read;
  const inEvidence = (value: unknown) => {
    const domain = siteDomain(bareDomain(value));
    return domain && seen.includes(domain) ? domain : null;
  };
  const supplied = siteDomain(bareDomain(input.domain)) || businessDomain || '';
  const practiceDomain =
    (supplied && isEmployerDomain(supplied) ? supplied : null) ??
    inEvidence(read.practice_domain);
  const listing = evidenceDomains(mapsListing)[0] ?? null;
  // Exa reads its own sources and names domains our snippets missed, but it
  // also names same-named strangers (smith@wustl.edu for a Phoenix surgeon).
  // So it only adds domains that our own evidence also contains.
  const exaDomains = (
    Array.isArray(exa.organization_domains) ? exa.organization_domains : []
  )
    .map((d) => inEvidence(d))
    .filter((d): d is string => Boolean(d));
  const otherDomains: string[] = [];
  for (const domain of [
    ...(Array.isArray(read.organization_domains)
      ? read.organization_domains
      : []
    ).map(inEvidence),
    ...exaDomains,
  ]) {
    if (domain && !otherDomains.includes(domain)) otherDomains.push(domain);
  }
  // The Maps listing for the name is often an unrelated business when the
  // name is common, so it counts only if the read named it or its evidence is
  // in the person's area.
  if (listing && !otherDomains.includes(listing)) otherDomains.push(listing);
  const named = (
    Array.isArray(read.organization_domains) ? read.organization_domains : []
  ).map(inEvidence);
  const located = locatedDomains(
    otherDomains,
    locationTokens(input, mapsListing, mapsAtAddress),
    web,
    firm,
    mapsAtAddress,
    mapsListing,
    published,
  );
  const organizations: string[] = [];
  for (const domain of [
    practiceDomain,
    ...located.filter((d) => d !== listing || named.includes(d)),
    ...(listing && located.includes(listing) ? [listing] : []),
  ]) {
    if (domain && !organizations.includes(domain)) organizations.push(domain);
  }
  attempts.exa = exa;
  // The read may restore a registry name's order or full surname, but never
  // swap in a different person (a colleague or relative in the evidence).
  const fits = (a: string, b: string) => {
    const x = letters(a);
    const y = letters(b);
    return Boolean(x && y && (x.includes(y) || y.includes(x)));
  };
  const readFirst = text(read.first_name);
  const readLast = text(read.last_name);
  const sameName =
    (fits(readFirst, names.first_name) && fits(readLast, names.last_name)) ||
    (fits(readFirst, names.last_name) && fits(readLast, names.first_name));
  const firstName = sameName ? readFirst : names.first_name;
  const lastName = sameName ? readLast : names.last_name;
  const exaEmail = text(exa.email).toLowerCase();
  const publishedEmails = publishedAddresses(evidence, firstName, lastName)
    .filter(
      ({ email, context }) =>
        organizations.includes(siteDomain(email.split('@')[1] ?? '')) ||
        // The practice's own words, not the person's name: a contractor's
        // business is often named after its owner ("Alvarez Roofing").
        // It must name the practice in the address's own domain, not just
        // share a word with the snippet (a namesake's affiliation).
        nameTokens(text(read.practice_name), business)
          .filter((t) => !letters(`${firstName} ${lastName}`).includes(t))
          .some(
            (t) =>
              context.includes(t) &&
              (email.split('@')[1] ?? '').split('.')[0]!.includes(t),
          ),
    )
    .map(({ email }) => email);
  for (const email of emailsIn(exaEmail)) {
    if (
      nameMatch(email, firstName, lastName) === 'surname' &&
      organizations.includes(siteDomain(email.split('@')[1] ?? ''))
    ) {
      publishedEmails.push(email);
    }
  }
  return {
    ...base,
    first_name: firstName,
    last_name: lastName,
    person_name: personName,
    practice_name: text(read.practice_name) || base.practice_name,
    practice_domain: practiceDomain,
    candidate_domains: organizations,
    organizations,
    published: publishedEmails,
    miss_reason: organizations.length ? null : 'no_candidate_domain',
  };
}

// ---------------------------------------------------------- mail domains ----

/**
 * The domains an organization's staff publish addresses on. One search per
 * organization: mayoclinic.org learns mayo.edu, Intermountain learns imail.org.
 * Kept when an address domain recurs, so one stray mention does not count.
 */
export async function learnMailDomains(
  ctx: Ctx,
  organizationDomain: string,
  organizationName: string | null,
): Promise<string[]> {
  const label = organizationName || organizationDomain;
  const results = trimWeb(
    rawOf(
      await ctx.tools.execute({
        staleAfterSeconds: 0,
        id: 'staff_addresses',
        tool: 'serper_google_search',
        input: { query: `"${label}" "Electronic address"`, num: 10, gl: 'us' },
        description: `Addresses published by ${label} staff.`,
      }),
    ),
  );
  const counts = new Map<string, number>();
  const onOwnPages = new Set<string>();
  for (const o of list(results.organic)) {
    let host = '';
    try {
      host = new URL(unwrapLink(o.link)).hostname.toLowerCase();
    } catch {
      // No usable link: the address still counts, but not as the
      // organization's own page.
    }
    const ownPage =
      host === organizationDomain || host.endsWith(`.${organizationDomain}`);
    for (const email of emailsIn(`${text(o.title)} ${text(o.snippet)}`)) {
      const domain = email.split('@')[1] ?? '';
      if (!isEmployerDomain(domain)) continue;
      counts.set(domain, (counts.get(domain) ?? 0) + 1);
      if (ownPage) onOwnPages.add(domain);
    }
  }
  // A recurring domain belongs to the organization only if it shares a word
  // with its name or domain (mayo.edu for Mayo Clinic) or appears on the
  // organization's own pages (imail.org on intermountainhealth.org), not to
  // whatever else the quoted name turned up.
  const words = nameTokens(label, organizationDomain.split('.')[0]);
  return [...counts.entries()]
    .filter(
      ([domain, n]) =>
        n >= 2 &&
        (domain === organizationDomain ||
          onOwnPages.has(domain) ||
          words.some((w) => domain.split('.')[0]!.includes(w))),
    )
    .sort((a, b) => b[1] - a[1])
    .map(([domain]) => domain)
    .slice(0, 2);
}

/** Candidate domains with each organization's learned mail domains in front. */
export function withMailDomains(
  candidates: string[],
  mailDomains: Map<string, string[]>,
): string[] {
  const out: string[] = [];
  for (const domain of candidates) {
    for (const d of [...(mailDomains.get(domain) ?? []), domain]) {
      if (!out.includes(d)) out.push(d);
    }
  }
  return out.slice(0, MAX_DOMAINS);
}

// --------------------------------------------------------- find & check ----

type Found = {
  email: string;
  source: string;
  status: 'confirmed' | 'unverifiable';
  detail: string;
};

export type FindResult = {
  email: string | null;
  status: EmailStatus;
  source: string | null;
  review_email: string | null;
  detail: string;
  tried: string[];
};

/**
 * Mailbox checks shared by the first pass and the colleague pass. An address
 * is confirmed only when it names the person, BounceBan calls it deliverable
 * and not accept-all, and a made-up address on its domain bounces. A weak name
 * match (first name or initials) is confirmed only on the firm's own domain;
 * elsewhere it is offered for review.
 */
export function emailChecker(
  ctx: Ctx,
  person: {
    first_name: string;
    last_name: string;
    business_name: string | null;
    practice_domain: string | null;
  },
  /** Mail domains learned for the practice: unverifiable addresses are kept only there. */
  practiceMail: string[] = [],
  /** Addresses an earlier pass already checked. */
  alreadyTried: string[] = [],
) {
  // An address that cannot be confirmed is still useful on the person's own
  // practice domain; elsewhere it is usually a same-named stranger
  // (larry_cantrell@nps.gov for a Florida roofer).
  const ownDomains = [person.practice_domain, ...practiceMail].filter(
    (d): d is string => Boolean(d),
  );
  const tried: string[] = [...alreadyTried];
  // Promises, so concurrent checks on one domain share one control call.
  const acceptsAny = new Map<string, Promise<boolean>>();
  let fallback: Found | null = null;
  let review: string | null = null;

  const domainAcceptsAny = (domain: string): Promise<boolean> => {
    const known = acceptsAny.get(domain);
    if (known) return known;
    const pending = (async () => {
      const control = rawOf(
        await ctx.tools.execute({
          staleAfterSeconds: 0,
          id: 'domain_control',
          tool: 'bounceban_verify_single',
          input: { email: `qzx.nonexistent.7731@${domain}` },
          description: `Check whether ${domain} accepts any address.`,
        }),
      );
      // Only a bounce proves the domain rejects strangers; unknown or risky
      // does not.
      return (
        control.result !== 'undeliverable' || control.is_accept_all === true
      );
    })();
    acceptsAny.set(domain, pending);
    return pending;
  };

  /**
   * `verdict` is the name-and-domain waterfall's own validation of an address
   * it found. That waterfall already verified it (Kitt, or BounceBan on an
   * accept-all domain), and a second BounceBan pass took 15-25 s per row, so
   * its `valid` and `catch_all` are taken as they are.
   */
  const consider = async (
    email: string,
    source: string,
    verdict: string | null = null,
  ): Promise<Found | null> => {
    const address = email.toLowerCase();
    if (tried.includes(address)) return null;
    tried.push(address);
    const domain = address.split('@')[1] ?? '';
    const match = nameMatch(address, person.first_name, person.last_name);
    if (!match || !isEmployerDomain(domain)) return null;
    let check: AnyRecord;
    let deliverable: boolean;
    let confirmed: boolean;
    if (verdict === 'valid' || verdict === 'catch_all') {
      check = { result: verdict };
      deliverable = true;
      confirmed = verdict === 'valid';
    } else {
      // The mailbox and the made-up control address are checked together;
      // each BounceBan call takes 10-60 s.
      const [mailbox, anyAccepted] = await Promise.all([
        ctx.tools
          .execute({
            staleAfterSeconds: 0,
            id: 'mailbox_check',
            tool: 'bounceban_verify_single',
            input: { email: address },
            description: `Mailbox check for ${address}.`,
          })
          .then((r) => rawOf(r)),
        domainAcceptsAny(domain),
      ]);
      check = mailbox;
      if (check.result === 'undeliverable') return null;
      deliverable =
        check.result === 'deliverable' && check.is_accept_all !== true;
      confirmed = deliverable && !anyAccepted;
    }
    if (match === 'weak' && !isFirmDomain(domain, person.business_name ?? '')) {
      if (confirmed && !review) review = address;
      return null;
    }
    const found: Found = {
      email: address,
      source,
      status: confirmed ? 'confirmed' : 'unverifiable',
      detail: verdict
        ? `waterfall verdict ${verdict}`
        : confirmed
          ? `deliverable, score ${text(check.score)}`
          : deliverable
            ? 'domain accepts any address'
            : `mailbox check ${text(check.result)}`,
    };
    if (confirmed) return found;
    // A guessed format is an answer only when confirmed.
    if (
      !fallback &&
      ownDomains.includes(domain) &&
      !source.startsWith('format:')
    ) {
      fallback = found;
    }
    return null;
  };

  const fullName = `${person.first_name} ${person.last_name}`;
  const datagma = async (domain: string) => {
    const r = rawOf(
      await ctx.tools.execute({
        staleAfterSeconds: 0,
        id: 'datagma_email',
        tool: 'datagma_find_email',
        input: {
          firstName: person.first_name,
          lastName: person.last_name,
          companyDomain: domain,
        },
        description: `Datagma for ${fullName} at ${domain}.`,
      }),
    );
    const status = text(r.status);
    return /valid/i.test(status) && !/invalid/i.test(status)
      ? text(r.email)
      : '';
  };

  /**
   * The standard name-and-domain waterfall (Kitt or QuickEnrich, Findymail,
   * Hunter) on one domain, then Datagma, which alone found initials-only
   * mailboxes such as hd@ironwoodcrc.com. The waterfall's answer still goes
   * through `consider`: it returned aa@bannerhealth.com, a known wrong person.
   */
  const findAt = async (
    domain: string,
    slot: 1 | 2 | 3,
  ): Promise<Found | null> => {
    // Datagma bills only a found address, so it runs alongside the waterfall
    // instead of after it.
    const [fromWaterfall, dg] = await Promise.all([
      waterfall(domain, slot),
      datagma(domain),
    ]);
    const hit = fromWaterfall.email
      ? await consider(
          fromWaterfall.email,
          fromWaterfall.source,
          fromWaterfall.verdict,
        )
      : null;
    if (hit) return hit;
    return dg ? consider(dg, 'datagma') : null;
  };

  const waterfallInput = (domain: string) => ({
    first_name: person.first_name,
    last_name: person.last_name,
    domain,
    ...(person.business_name ? { company_name: person.business_name } : {}),
  });
  // Literal keys: each child call site must be static for replay.
  const waterfall = async (
    domain: string,
    slot: 1 | 2 | 3,
  ): Promise<{ email: string; source: string; verdict: string | null }> => {
    const output = childOutput(
      slot === 1
        ? await ctx.runPlay(
            'domain_waterfall_1',
            'prebuilt/name-and-domain-to-email-waterfall',
            waterfallInput(domain),
            { description: `Work-email waterfall at ${domain}.` },
          )
        : slot === 2
          ? await ctx.runPlay(
              'domain_waterfall_2',
              'prebuilt/name-and-domain-to-email-waterfall',
              waterfallInput(domain),
              { description: `Work-email waterfall at ${domain}.` },
            )
          : await ctx.runPlay(
              'domain_waterfall_3',
              'prebuilt/name-and-domain-to-email-waterfall',
              waterfallInput(domain),
              { description: `Work-email waterfall at ${domain}.` },
            ),
    );
    return {
      email: text(output.email),
      source: `waterfall:${text(output.email_source) || 'unknown'}`,
      verdict: text(output.email_validation_status) || null,
    };
  };

  /**
   * Common formats on the person's own practice domain, once the finders
   * miss. Only where a made-up address bounces: on an accept-all domain every
   * guess would pass the check.
   */
  const guessAt = async (domain: string): Promise<Found | null> => {
    if (await domainAcceptsAny(domain)) return null;
    const f = letters(person.first_name);
    const l = letters(person.last_name);
    if (!f || !l) return null;
    // All formats at once: one BounceBan wait instead of four in a row.
    const hits = await Promise.all(
      GUESS_FORMATS.map((format) =>
        consider(`${PATTERNS[format]!(f, l)}@${domain}`, `format:${format}`),
      ),
    );
    for (const hit of hits) if (hit) return hit;
    return null;
  };

  const result = (hit: Found | null): FindResult => {
    const best = hit ?? fallback;
    return {
      email: best?.email ?? null,
      status: best?.status ?? 'not_found',
      source: best?.source ?? null,
      review_email: best?.status === 'confirmed' ? null : review,
      detail: best?.detail ?? '',
      tried,
    };
  };
  return { consider, findAt, guessAt, domainAcceptsAny, result };
}

/** Published addresses first, then each candidate domain in order. */
export async function findWorkEmail(
  ctx: Ctx,
  person: ResolvedPerson,
  domains: string[],
  practiceMail: string[] = [],
): Promise<FindResult> {
  const check = emailChecker(ctx, person, practiceMail);
  for (const email of person.published) {
    const hit = await check.consider(email, 'published');
    if (hit) return check.result(hit);
  }
  // ponytail: three domains at most (the practice's first); each runs a full
  // waterfall. Raise it only if measured rows show a fourth domain mattering.
  const slots = [1, 2, 3] as const;
  const tryDomains = domains.slice(0, 3);
  for (let index = 0; index < tryDomains.length; index += 1) {
    const hit = await check.findAt(tryDomains[index]!, slots[index]!);
    if (hit) return check.result(hit);
  }
  if (person.practice_domain) {
    const guess = await check.guessAt(person.practice_domain);
    if (guess) return check.result(guess);
  }
  return check.result(null);
}

// ----------------------------------------------------- colleague pass ----

/** Formats guessed on a practice domain, most common first (first name last: it is a weak match). */
const GUESS_FORMATS = ['flast', 'first.last', 'firstl', 'first'];

const PATTERNS: Record<string, (f: string, l: string) => string> = {
  'first.last': (f, l) => `${f}.${l}`,
  flast: (f, l) => `${f[0]}${l}`,
  'last.first': (f, l) => `${l}.${f}`,
  firstlast: (f, l) => `${f}${l}`,
  'f.last': (f, l) => `${f[0]}.${l}`,
  first_last: (f, l) => `${f}_${l}`,
  lastf: (f, l) => `${l}${f[0]}`,
  'first.l': (f, l) => `${f}.${l[0]}`,
  firstl: (f, l) => `${f}${l[0]}`,
  first: (f) => f,
};

/** Which address format a confirmed address uses. */
export function formatOf(
  email: string,
  first: string,
  last: string,
): string | null {
  const local = (email.split('@')[0] ?? '').toLowerCase();
  const f = letters(first);
  const l = letters(last);
  if (!f || !l) return null;
  for (const [format, render] of Object.entries(PATTERNS)) {
    if (render(f, l) === local) return format;
  }
  return null;
}

export type Colleague = {
  street_key: string;
  email: string;
  first_name: string;
  last_name: string;
};

/**
 * Retry an unconfirmed person on the domains confirmed for colleagues at the
 * same street address, then each candidate domain's learned (or most common)
 * address formats.
 */
export async function colleagueRetry(
  ctx: Ctx,
  person: ResolvedPerson,
  domains: string[],
  colleagues: Colleague[],
  practiceMail: string[] = [],
  alreadyTried: string[] = [],
): Promise<FindResult | null> {
  const formats = new Map<string, string[]>();
  const neighbours: string[] = [];
  for (const c of colleagues) {
    const domain = c.email.split('@')[1] ?? '';
    const format = formatOf(c.email, c.first_name, c.last_name);
    if (format) formats.set(domain, [...(formats.get(domain) ?? []), format]);
    if (
      person.street_key &&
      c.street_key === person.street_key &&
      !domains.includes(domain) &&
      !neighbours.includes(domain)
    ) {
      neighbours.push(domain);
    }
  }
  // The first pass already guessed the common formats on the practice domain,
  // so only colleagues' domains and their learned formats can add anything.
  const targets = unique([
    ...neighbours,
    ...domains.filter((d) => formats.has(d)),
  ]).slice(0, MAX_DOMAINS);
  if (targets.length === 0) return null;
  const check = emailChecker(ctx, person, practiceMail, alreadyTried);
  const f = letters(person.first_name);
  const l = letters(person.last_name);
  const slots = [1, 2, 3] as const;
  for (const domain of targets) {
    let neighbour = -1;
    for (let i = 0; i < Math.min(3, neighbours.length); i += 1) {
      if (neighbours[i] === domain) neighbour = i;
    }
    // At most three neighbour domains get a full waterfall.
    if (neighbour >= 0 && neighbour < 3) {
      const hit = await check.findAt(domain, slots[neighbour]!);
      if (hit) return check.result(hit);
    }
    // Guesses prove nothing where any address is accepted.
    if (await check.domainAcceptsAny(domain)) continue;
    const known = unique(formats.get(domain) ?? []).slice(0, 2);
    const hits = await Promise.all(
      known.map((format) => {
        const render = PATTERNS[format];
        return render
          ? check.consider(`${render(f, l)}@${domain}`, `format:${format}`)
          : Promise.resolve(null);
      }),
    );
    for (const hit of hits) if (hit) return check.result(hit);
  }
  return check.result(null);
}

// ------------------------------------------------------------ personal ----

/** The personal-email prebuilt, on a work-email miss, when asked for. */
export async function personalEmail(
  ctx: Ctx,
  person: ResolvedPerson,
): Promise<string | null> {
  const output = childOutput(
    await ctx.runPlay(
      'personal_email',
      'prebuilt/personal-email',
      {
        first_name: person.first_name,
        last_name: person.last_name,
        ...(person.practice_domain ? { domain: person.practice_domain } : {}),
        ...(person.practice_name ? { company_name: person.practice_name } : {}),
      },
      { description: 'No confirmed work email: find a personal email.' },
    ),
  );
  return text(output.personal_email) || null;
}

/** Final shape; a better (confirmed) colleague-pass result replaces the first. */
export function professionalResult(
  person: ResolvedPerson,
  first: FindResult | null,
  retry: FindResult | null,
  personal: string | null,
  emailRequested = true,
): ProfessionalEmailResult {
  const fullName = [person.first_name, person.last_name]
    .filter(Boolean)
    .join(' ');
  if (!emailRequested) {
    return {
      email: null,
      email_status: 'not_requested',
      email_source: null,
      review_email: null,
      personal_email: null,
      person_name: person.person_name ?? (fullName || null),
      practice_name: person.practice_name,
      practice_domain: person.practice_domain,
      miss_reason: person.miss_reason,
      attempts: {
        ...person.attempts,
        candidate_domains: person.candidate_domains,
      },
    };
  }
  const best =
    retry && (retry.status === 'confirmed' || (!first?.email && retry.email))
      ? retry
      : first;
  return {
    email: best?.email ?? null,
    email_status: best?.status ?? 'not_found',
    email_source: best?.source ?? null,
    review_email: best?.review_email ?? retry?.review_email ?? null,
    personal_email: personal,
    person_name: person.person_name ?? (fullName || null),
    practice_name: person.practice_name,
    practice_domain: person.practice_domain,
    miss_reason:
      best?.status === 'confirmed' || best?.email
        ? null
        : (person.miss_reason ?? 'no_confirmed_email'),
    attempts: {
      ...person.attempts,
      candidate_domains: person.candidate_domains,
      ...(first ? { first_pass: first } : {}),
      ...(retry ? { colleague_pass: retry } : {}),
    },
  };
}

function wantsPersonal(input: ProfessionalEmailInput): boolean {
  return text(input.personal_email) !== 'never';
}

/** Email finding is opt-in: by default the play only finds the person. */
export function wantsEmail(input: ProfessionalEmailInput): boolean {
  return input.get_email === true || text(input.get_email) === 'true';
}

/** One row, without the colleague pass (which needs other rows). */
export async function resolveProfessionalEmail(
  ctx: Ctx,
  input: ProfessionalEmailInput,
): Promise<ProfessionalEmailResult> {
  const person = await resolvePerson(ctx, input);
  if (!wantsEmail(input))
    return professionalResult(person, null, null, null, false);
  if (
    person.miss_reason === 'missing_name' ||
    person.miss_reason === 'owner_not_found'
  ) {
    return professionalResult(person, null, null, null);
  }
  const mailDomains = new Map<string, string[]>();
  // Same two organizations the batch play learns, each under its own name.
  for (const organization of person.organizations.slice(0, 2)) {
    const name =
      organization === person.practice_domain ? person.practice_name : null;
    mailDomains.set(
      organization,
      await learnMailDomains(ctx, organization, name),
    );
  }
  const first = await findWorkEmail(
    ctx,
    person,
    withMailDomains(person.candidate_domains, mailDomains),
    mailDomains.get(person.practice_domain ?? '') ?? [],
  );
  const personal =
    !first.email && wantsPersonal(input)
      ? await personalEmail(ctx, person)
      : null;
  return professionalResult(person, first, null, personal);
}

export { wantsPersonal };

export function professionalEmailField<
  Field extends keyof ProfessionalEmailResult,
>(row: AnyRecord, field: Field) {
  const value = record(row.email_result)[field];
  return (value ?? null) as ProfessionalEmailResult[Field] | null;
}
