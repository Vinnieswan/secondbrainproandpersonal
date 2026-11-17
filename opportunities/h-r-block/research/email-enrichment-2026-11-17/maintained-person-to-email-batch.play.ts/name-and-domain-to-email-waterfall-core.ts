import { CtxFetchHttpError, isProviderUnavailable, steps } from 'deepline';
import type {
  ColumnMap,
  CsvInput,
  DeeplinePlayRuntimeContext,
  ToolExecuteResult,
} from 'deepline';

export type EmailDomainCheckMode = 'any' | 'auto' | 'prefer' | 'strict';

export type PersonData = Record<string, unknown> & {
  first_name: string;
  last_name: string;
  domain: string;
  company_name?: string;
  linkedin_url?: string;
};

export type PersonEmailWaterfallInput = PersonData & {
  strict_domain?: boolean | EmailDomainCheckMode;
  alternate_domains?: string[];
  staleAfterSeconds?: number;
};

export const DEFAULT_COLUMNS = {
  first_name: 'FIRST_NAME',
  last_name: 'LAST_NAME',
  domain: 'COMPANY_DOMAIN',
  company_name: 'COMPANY_NAME',
  linkedin_url: 'LINKEDIN_URL',
} as const satisfies Record<string, string>;

function trimmedString(value: unknown): string {
  return typeof value === 'string' ? value.trim() : '';
}

function normalizeDomain(value: unknown): string {
  const raw = trimmedString(value).toLowerCase();
  if (!raw) return '';
  const withoutProtocol = raw.replace(/^[a-z][a-z0-9+.-]*:\/\//i, '');
  const withoutPath = withoutProtocol.split(/[/?#]/, 1)[0] ?? '';
  return withoutPath.replace(/^www\./, '');
}

function isLikelyDomain(value: string): boolean {
  const domain = normalizeDomain(value);
  if (!domain || domain.length > 253) return false;
  if (domain.includes('..') || domain.startsWith('.') || domain.endsWith('.'))
    return false;
  if (!/^[a-z0-9.-]+\.[a-z]{2,}$/i.test(domain)) return false;
  return domain
    .split('.')
    .every((label) => /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$/i.test(label));
}

export function normalizedCompanyDomain(value: unknown): string | null {
  const domain = normalizeDomain(value);
  return isLikelyDomain(domain) ? domain : null;
}

export function normalizeAlternateEmailDomains(
  value: unknown,
): string[] | undefined {
  if (value === undefined) return undefined;
  if (!Array.isArray(value))
    throw new Error('alternate_domains must be an array of domains.');
  const domains = value.map((item: unknown) => {
    const domain = trimmedString(item).toLowerCase();
    if (!/^[a-z0-9.-]+$/.test(domain) || !isLikelyDomain(domain))
      throw new Error('Every alternate_domains entry must be a valid domain.');
    return domain;
  });
  return [...new Set(domains)];
}

function emailLocalName(value: string): string {
  return value
    .trim()
    .toLowerCase()
    .normalize('NFD')
    .replace(/\p{M}/gu, '')
    .replace(/[^a-z0-9]/g, '');
}

function isLikelyEmail(value: string): boolean {
  const email = value.trim().toLowerCase();
  if (!/^[^\s@]+@[a-z0-9.-]+\.[a-z]{2,}$/i.test(email)) return false;
  const [local, domain] = email.split('@');
  if (!local || !domain) return false;
  if (local.startsWith('.') || local.endsWith('.') || local.includes('..'))
    return false;
  if (domain.startsWith('.') || domain.endsWith('.') || domain.includes('..'))
    return false;
  return true;
}

function normalizePersonEmailInput(row: PersonData): PersonData {
  const first_name = trimmedString(row.first_name);
  const last_name = trimmedString(row.last_name);
  const domain = normalizeDomain(row.domain);
  const company_name = trimmedString(row.company_name);
  const linkedin_url = trimmedString(row.linkedin_url);

  return {
    ...row,
    first_name,
    last_name,
    domain,
    company_name: company_name || undefined,
    linkedin_url: linkedin_url || undefined,
  };
}

type PersonEmailState = PersonEmailWaterfallInput & {
  mail_domain?: unknown;
  pattern_first_at?: unknown;
  pattern_flast?: unknown;
  pattern_first_dot_last?: unknown;
  pattern_firstl?: unknown;
  pattern_firstlast?: unknown;
  hunter_email?: unknown;
  leadmagic_email?: unknown;
  datagma_email?: unknown;
  findymail_email?: unknown;
  icypeas_email?: unknown;
  prospeo_verified_email?: unknown;
  native_email?: unknown;
  fullenrich_email?: unknown;
  contactout_email?: unknown;
  pdl_email?: unknown;
  quickenrich_email?: unknown;
  trykitt_email?: unknown;
};

/**
 * How the default waterfall checks a finder's address before accepting it.
 * `kitt` (default) verifies QuickEnrich and Hunter hits with Kitt; Kitt's own
 * finder verdict needs no second call. `zerobounce` verifies every finder hit
 * with ZeroBounce. `none` accepts finder hits unverified (`validated: false`);
 * Kitt finder hits still carry Kitt's verdict.
 */
export type EmailValidationMode = 'none' | 'kitt' | 'zerobounce';

/** Resolve the play's optional `validation` input; unknown values fail loudly. */
export function emailValidationMode(value: unknown): EmailValidationMode {
  if (value === undefined || value === null || value === '') return 'kitt';
  if (value === 'none' || value === 'kitt' || value === 'zerobounce') {
    return value;
  }
  throw new Error(
    `validation must be one of none, kitt, zerobounce; received ${JSON.stringify(value)}.`,
  );
}

export type EmailValidationStatus =
  | 'valid'
  | 'catch_all'
  | 'agreed'
  | 'unvalidated';

export type EmailWaterfallResult = {
  email: string | null;
  source: string | null;
  /**
   * Whether the selected email passed the waterfall's validation.
   * The default waterfall leaves unresolved catch-all results unverified.
   */
  validated: boolean;
  /**
   * How the email was checked. `valid` means validation succeeded.
   * `catch_all` identifies an unresolved mailbox on a domain that accepts
   * every address. `agreed` identifies an address returned by two finders
   * after a mailbox check rejected it. `unvalidated` means the email was
   * returned without validation. Null means no email was selected.
   */
  validation_status: EmailValidationStatus | null;
  /** All executed waterfall legs, including provider-unavailable outcomes. */
  attempts: Record<string, unknown>;
  waterfall_attempts: Record<string, unknown>;
};

const EMAIL_SOURCE_FIELDS = [
  'hunter_email',
  'leadmagic_email',
  'datagma_email',
  'findymail_email',
  'icypeas_email',
  'prospeo_verified_email',
  'native_email',
  'fullenrich_email',
  'contactout_email',
  'pdl_email',
  'quickenrich_email',
  'trykitt_email',
  'pattern_first_at',
  'pattern_flast',
  'pattern_first_dot_last',
  'pattern_firstl',
  'pattern_firstlast',
] as const;

function stringOrNull(value: unknown): string | null {
  if (Array.isArray(value)) {
    for (const item of value) {
      const candidate = stringOrNull(item);
      if (candidate) return candidate;
    }
    return null;
  }
  return typeof value === 'string' && value.trim() ? value.trim() : null;
}

function emailSourceFromPersonEmailState(
  row: Record<string, unknown>,
): string | null {
  return nextEmailFromPersonEmailState(row).source;
}

function emailFromPersonEmailState(row: PersonEmailState): string | null {
  return nextEmailFromPersonEmailState(row).email;
}

function nextEmailFromPersonEmailState(
  row: Record<string, unknown>,
): EmailWaterfallResult {
  // Recheck historical step strings too: a cached success may predate domain matching.
  const acceptedDomains = acceptedMailDomains(row);
  const attempts: Record<string, unknown> = {
    ...('mail_domain' in row ? { mail_domain: row.mail_domain } : {}),
    ...Object.fromEntries(
      EMAIL_SOURCE_FIELDS.filter((field) => field in row).map((field) => {
        if (
          isAcceptedAlternateEmail(row[field]) ||
          isAcceptedCatchAllEmail(row[field]) ||
          isAgreedEmail(row[field])
        )
          return [field, row[field]];
        const email = validEmailCandidate(row[field]);
        return [
          field,
          email
            ? (emailDomainMismatch(email, acceptedDomains) ?? email)
            : row[field],
        ];
      }),
    ),
  };
  for (const field of EMAIL_SOURCE_FIELDS) {
    const value = stepEmail(attempts[field]);
    if (value !== null) {
      return {
        email: value,
        source: field,
        validated: true,
        validation_status: isCatchAllAcceptance(attempts[field])
          ? 'catch_all'
          : 'valid',
        attempts,
        waterfall_attempts: attempts,
      };
    }
  }
  // Two finders agreed on an address the mailbox check would not confirm.
  for (const field of EMAIL_SOURCE_FIELDS) {
    const value = agreedStepEmail(attempts[field]);
    if (value !== null) {
      return {
        email: value,
        source: field,
        validated: false,
        validation_status: 'agreed',
        attempts,
        waterfall_attempts: attempts,
      };
    }
  }
  // `validation: 'none'` accepts a finder hit without a mailbox check. It
  // still answers the row, but never as validated.
  for (const field of EMAIL_SOURCE_FIELDS) {
    const value = unvalidatedStepEmail(attempts[field]);
    if (value !== null) {
      return {
        email: value,
        source: field,
        validated: false,
        validation_status: 'unvalidated',
        attempts,
        waterfall_attempts: attempts,
      };
    }
  }
  return {
    email: null,
    source: null,
    validated: false,
    validation_status: null,
    attempts,
    waterfall_attempts: attempts,
  };
}

function emailResultFromPersonEmailState(
  row: PersonEmailState,
): EmailWaterfallResult {
  return nextEmailFromPersonEmailState(row);
}

export function emailResultField(
  row: Record<string, unknown>,
  field: 'email' | 'source' | 'validated' | 'validation_status',
): string | boolean | null {
  const result = row.email_result;
  if (result === null || typeof result !== 'object' || Array.isArray(result)) {
    return null;
  }
  const value = (result as Record<string, unknown>)[field];
  if (field === 'validated') return value === true;
  return stringOrNull(value);
}

export function emailResultAttempts(
  row: Record<string, unknown>,
): Record<string, unknown> {
  const result = row.email_result;
  if (result === null || typeof result !== 'object' || Array.isArray(result)) {
    return {};
  }
  const attempts = (result as Record<string, unknown>).attempts;
  return attempts !== null &&
    typeof attempts === 'object' &&
    !Array.isArray(attempts)
    ? (attempts as Record<string, unknown>)
    : {};
}

export function emailResultWaterfallAttempts(
  row: Record<string, unknown>,
): Record<string, unknown> {
  return emailResultAttempts(row);
}

type ValidationStatusResult = ToolExecuteResult<unknown>;

type SafeToolExecutionRequest = {
  id: string;
  tool: string;
  input: Record<string, unknown>;
  description?: string;
  force?: boolean;
  staleAfterSeconds?: number | null;
  timeoutMs?: number;
  receiptWaitMs?: number;
  retry?: {
    maximumAttempts: number;
    initialIntervalMs?: number;
    maximumIntervalMs?: number;
  };
};

function emailReadOptions(staleAfterSeconds = 0) {
  if (!Number.isSafeInteger(staleAfterSeconds) || staleAfterSeconds < 0) {
    throw new Error('staleAfterSeconds must be a non-negative whole number.');
  }
  return { staleAfterSeconds };
}

type EmailWaterfallStepContext = {
  tools: {
    execute(request: SafeToolExecutionRequest): Promise<ValidationStatusResult>;
  };
  // Optional so a tools-only test double still runs; without it the MX check
  // is recorded as inconclusive and the patterns run as before.
  fetch?: DeeplinePlayRuntimeContext['fetch'];
  run?: { id: string };
};
type EmailCandidate = {
  email?: unknown;
  type?: unknown;
  isVerified?: unknown;
};

function isEmailCandidate(value: unknown): value is EmailCandidate {
  return value !== null && typeof value === 'object';
}

function isWorkEmailCandidate(value: unknown): value is EmailCandidate {
  return isEmailCandidate(value) && value.type === 'work';
}

// This module is compiled into an inline prebuilt handler, whose runtime
// import boundary permits only `deepline`. Keep this small provider-label
// normalization local rather than importing a shared helper.
function normalizedEmailValidationStatus(value: string | null): string | null {
  const status = value?.trim().toLowerCase();
  if (!status) return null;
  switch (status) {
    case 'deliverable':
      return 'valid';
    case 'undeliverable':
      return 'invalid';
    case 'risky':
      return 'unknown';
    default:
      return status;
  }
}

function validationEvidence(execution: ValidationStatusResult): {
  status: string;
  catchAll: boolean;
  evidence: Record<string, unknown> | null;
} {
  const data =
    execution.toolResponse.rawV2 != null &&
    typeof execution.toolResponse.rawV2 === 'object' &&
    !Array.isArray(execution.toolResponse.rawV2)
      ? (execution.toolResponse.rawV2 as Record<string, unknown>)
      : {};
  const readStatus = (value: unknown): string | null => {
    if (typeof value === 'string' && value.trim()) return value.trim();
    if (value && typeof value === 'object' && !Array.isArray(value)) {
      const record = value as Record<string, unknown>;
      return (
        stringOrNull(record.status) ??
        stringOrNull(record.verdict) ??
        (record.verified === true ? 'valid' : null)
      );
    }
    return null;
  };
  const nestedData =
    data.data && typeof data.data === 'object' && !Array.isArray(data.data)
      ? (data.data as Record<string, unknown>)
      : {};
  const values = [
    execution.extractedValues?.email_status?.get(),
    execution.extractedValues?.status?.get(),
    data.email_status,
    data.status,
    data.result,
    nestedData.email_status,
    nestedData.result,
  ];
  const status =
    normalizedEmailValidationStatus(
      values.map(readStatus).find((value) => value !== null) ?? null,
    ) ?? '';
  const evidence =
    values.find(
      (value): value is Record<string, unknown> =>
        value !== null && typeof value === 'object' && !Array.isArray(value),
    ) ?? null;
  const catchAll =
    ['catch_all', 'valid_catch_all', 'accept_all', 'catchall'].includes(
      status,
    ) ||
    [data, nestedData, ...values].some((value) => {
      if (!value || typeof value !== 'object' || Array.isArray(value))
        return false;
      const record = value as Record<string, unknown>;
      const signals = record.signals as Record<string, unknown> | undefined;
      return signals?.catch_all === true || record.catchall_domain === true;
    });
  return { status, catchAll, evidence };
}

function validationStatus(execution: ValidationStatusResult): string {
  return validationEvidence(execution).status;
}

// A finder (or a generated pattern guess) produced a candidate, and the
// zerobounce_validate call that ran afterward (and billed) rejected
// it. Distinct from a bare `null` (no candidate at all, or step skipped) so
// waterfall_attempts shows what a charged validation call actually returned.
function emailValidationRejected(
  candidate: string,
  status: string,
): Record<string, unknown> {
  return {
    outcome: 'validation_rejected',
    candidate_email: candidate,
    validation_status: status || null,
  };
}

// The provider's own finder call completed but returned nothing usable.
// Distinct from a bare `null`, which also means "skipped by runIf and never
// called." Only used after a real tool call, never before one.
// Finders that look the person up. Pattern guesses are left out: a guess that
// matches a finder's answer is not independent evidence.
const IDENTITY_FINDER_FIELDS = EMAIL_SOURCE_FIELDS.filter(
  (field) => !field.startsWith('pattern_'),
);

type AgreedEmail = {
  outcome: 'accepted_by_agreement';
  email: string;
  agreed_with: string;
  prior_validation_status: string | null;
  evidence?: Record<string, unknown>;
};

function isAgreedEmail(value: unknown): value is AgreedEmail {
  return (
    value !== null &&
    typeof value === 'object' &&
    (value as Record<string, unknown>).outcome === 'accepted_by_agreement' &&
    typeof (value as Record<string, unknown>).email === 'string'
  );
}

function agreedStepEmail(value: unknown): string | null {
  return isAgreedEmail(value) ? validEmailCandidate(value.email) : null;
}

/**
 * What an earlier finder in this row already learned about this exact
 * address. The verdict is reused, so the same mailbox check is never paid for
 * twice (a run uses one validation mode, so it is the same verifier's verdict,
 * MillionVerifier recheck included).
 *
 * - Kitt rejected it on its identity check alone (`invalid_identity_provider`,
 *   no SMTP verdict): a second finder returning it is independent evidence,
 *   so it is accepted as `agreed`. On 300 users rows every Kitt rejection was
 *   an identity rejection: two-finder ones were right 5/5, one-finder ones
 *   2/6.
 * - Rejected by the mail server (Kitt SMTP, ZeroBounce): the same rejection
 *   stands; it is never overruled.
 * - Left `unknown`: the same verdict stands and the address stays
 *   unconfirmed. With every verifier down it carries no verdict at all.
 *
 * A provider error is not a verdict, so it is checked again. Rejections for
 * the wrong domain never get here: the finder's own domain check fails first.
 */
function reuseEarlierVerdict(
  row: Record<string, unknown>,
  candidate: string,
  source: string,
  alternateEvidence: Record<string, unknown> | null,
  saved?: unknown,
): string | Record<string, unknown> | null {
  const included = row.included_email as
    | { attempts?: Record<string, unknown> }
    | undefined;
  const earlier: Array<[string, unknown]> = [
    ...IDENTITY_FINDER_FIELDS.map(
      (field) => [field, row[field]] as [string, unknown],
    ),
    ...IDENTITY_FINDER_FIELDS.map(
      (field) => [field, included?.attempts?.[field]] as [string, unknown],
    ),
  ];
  for (const [field, value] of earlier) {
    if (field === source || !value || typeof value !== 'object') continue;
    const record = value as Record<string, unknown>;
    const prior = validEmailCandidate(record.candidate_email);
    if (!prior || prior.toLowerCase() !== candidate.toLowerCase()) continue;
    if (record.outcome === 'validation_rejected') {
      if (record.rejection_reason === KITT_IDENTITY_INVALID) {
        return {
          outcome: 'accepted_by_agreement',
          email: candidate,
          agreed_with: field,
          prior_validation_status: stringOrNull(record.validation_status),
          ...(alternateEvidence ? { evidence: alternateEvidence } : {}),
        } satisfies AgreedEmail;
      }
      return { ...record, candidate_email: candidate, reused_from: field };
    }
    if (
      record.outcome === 'validation_uncertain' &&
      record.outcome_reason !== 'catch_all_pattern_guess'
    ) {
      return {
        outcome: 'validation_uncertain',
        outcome_reason: 'reused_verdict',
        candidate_email: candidate,
        validation_status: record.validation_status ?? null,
        reused_from: field,
      };
    }
  }
  if (
    typeof saved === 'string' &&
    saved.toLowerCase() === candidate.toLowerCase()
  )
    return saved;
  if (
    (isAcceptedAlternateEmail(saved) || isAcceptedCatchAllEmail(saved)) &&
    saved.email.toLowerCase() === candidate.toLowerCase()
  )
    return saved;
  return null;
}

function noResultOutcome(): Record<string, unknown> {
  return { status: 'no_result', outcome: 'no_result' };
}

// Mailbox validity does not establish that an address belongs to the requested
// company. Require one of the row's accepted mail domains exactly: the input
// domain, plus the mail domain `mail_domain` resolved from independent
// evidence (DNS + PDL). Aliases must never be inferred from a provider's email
// alone; see `finderDomainCheck` for the per-candidate evidence path.
function acceptedMailDomains(row: Record<string, unknown>): string[] | null {
  if (allowsAnyEmailDomain(row)) return null;
  const domains = [normalizeDomain(row.domain)];
  if (strictEmailDomain(row)) return domains;
  const explicit = normalizeAlternateEmailDomains(row.alternate_domains);
  if (explicit) return [...new Set([...domains, ...explicit])];
  const check = mailDomainCheck(row);
  for (const domain of check?.accepted_domains ?? []) {
    if (!domains.includes(domain)) domains.push(domain);
  }
  return domains;
}

function strictEmailDomain(row: Record<string, unknown>): boolean {
  return row.strict_domain === true || row.strict_domain === 'strict';
}

function allowsAnyEmailDomain(row: Record<string, unknown>): boolean {
  return row.strict_domain === 'any' && row.alternate_domains === undefined;
}

export function emailDomain(candidate: string): string {
  return candidate.split('@')[1]?.toLowerCase() ?? '';
}

function emailDomainMismatch(
  candidate: string,
  acceptedDomains: string[] | null,
): Record<string, unknown> | null {
  if (acceptedDomains === null) return null;
  const returned = emailDomain(candidate);
  if (acceptedDomains.includes(returned)) return null;
  return {
    outcome: 'domain_mismatch',
    candidate_email: candidate,
    expected_domain: acceptedDomains[0] ?? '',
    accepted_domains: acceptedDomains,
    returned_domain: returned,
  };
}

/**
 * A finder hit on a different domain that independent evidence tied to the
 * input company (see `alternateDomainEvidence`) and ZeroBounce then validated.
 * It is an object, not a bare string, so later `runIf` gates and the final
 * selector can tell an evidenced alternate from an unverified mismatch.
 */
type AcceptedAlternateEmail = {
  outcome: 'accepted_alternate_domain';
  email: string;
  returned_domain: string;
  evidence: Record<string, unknown>;
  validation_status?: 'catch_all';
};

/**
 * A finder hit the validator accepted only as catch-all: the domain takes
 * every address, so the mailbox check cannot tell this person's address from
 * a guess. Still an answer, but the result reports it as `catch_all`.
 */
type AcceptedCatchAllEmail = {
  outcome: 'accepted_catch_all';
  email: string;
  validation_status: 'catch_all';
};

function isAcceptedCatchAllEmail(
  value: unknown,
): value is AcceptedCatchAllEmail {
  return (
    value !== null &&
    typeof value === 'object' &&
    (value as Record<string, unknown>).outcome === 'accepted_catch_all' &&
    typeof (value as Record<string, unknown>).email === 'string'
  );
}

/** An accepted step value whose validator said catch-all. */
function isCatchAllAcceptance(value: unknown): boolean {
  return (
    isAcceptedCatchAllEmail(value) ||
    (isAcceptedAlternateEmail(value) && value.validation_status === 'catch_all')
  );
}

function isAcceptedAlternateEmail(
  value: unknown,
): value is AcceptedAlternateEmail {
  return (
    value !== null &&
    typeof value === 'object' &&
    (value as Record<string, unknown>).outcome ===
      'accepted_alternate_domain' &&
    typeof (value as Record<string, unknown>).email === 'string'
  );
}

function validatedEmail(
  raw: ValidationStatusResult,
  candidate: string,
  row: Record<string, unknown>,
  alternateEvidence: Record<string, unknown> | null = null,
  origin: 'pattern_guess' | 'identity_finder' = 'identity_finder',
): string | Record<string, unknown> {
  const { status, catchAll, evidence } = validationEvidence(raw);
  if (origin === 'pattern_guess' && catchAll) {
    return {
      outcome: 'validation_uncertain',
      outcome_reason: 'catch_all_pattern_guess',
      candidate_email: candidate,
      candidate_origin: origin,
      validation_status: status || null,
      validation_evidence: evidence,
    };
  }
  if (
    status !== 'valid' &&
    !(
      origin === 'identity_finder' &&
      (status === 'valid_catch_all' || status === 'catch_all')
    )
  ) {
    return emailValidationRejected(candidate, status);
  }
  const email = stringOrNull(raw.extractedValues?.email?.get()) ?? candidate;
  if (email.toLowerCase() !== candidate.toLowerCase()) {
    return emailValidationRejected(candidate, 'email_mismatch');
  }
  return acceptedValidatedEmail(
    email,
    candidate,
    row,
    alternateEvidence,
    catchAll,
  );
}

function acceptedValidatedEmail(
  email: string,
  candidate: string,
  row: Record<string, unknown>,
  alternateEvidence: Record<string, unknown> | null,
  catchAll = false,
): string | Record<string, unknown> {
  if (alternateEvidence && emailDomain(email) === emailDomain(candidate)) {
    return {
      outcome: 'accepted_alternate_domain',
      email,
      returned_domain: emailDomain(email),
      evidence: alternateEvidence,
      ...(catchAll ? { validation_status: 'catch_all' as const } : {}),
    } satisfies AcceptedAlternateEmail;
  }
  const mismatch = emailDomainMismatch(email, acceptedMailDomains(row));
  if (mismatch) return mismatch;
  return catchAll
    ? ({
        outcome: 'accepted_catch_all',
        email,
        validation_status: 'catch_all',
      } satisfies AcceptedCatchAllEmail)
    : email;
}

function validEmailCandidate(candidate: unknown): string | null {
  const email = stringOrNull(candidate);
  if (!email || !isLikelyEmail(email)) return null;
  return email;
}

/** The email a completed step accepted, or null. */
function stepEmail(value: unknown): string | null {
  if (isAcceptedAlternateEmail(value) || isAcceptedCatchAllEmail(value))
    return validEmailCandidate(value.email);
  return validEmailCandidate(value);
}

/**
 * A finder hit accepted under `validation: 'none'`: no mailbox check ran, so
 * the selector returns it with `validated: false`. Its domain already passed
 * `finderDomainCheck`.
 */
type UnvalidatedEmail = {
  outcome: 'unvalidated';
  email: string;
  validation: 'none';
  evidence?: Record<string, unknown>;
};

function isUnvalidatedEmail(value: unknown): value is UnvalidatedEmail {
  return (
    value !== null &&
    typeof value === 'object' &&
    (value as Record<string, unknown>).outcome === 'unvalidated' &&
    typeof (value as Record<string, unknown>).email === 'string'
  );
}

function unvalidatedStepEmail(value: unknown): string | null {
  return isUnvalidatedEmail(value) ? validEmailCandidate(value.email) : null;
}

function unvalidatedEmail(
  candidate: string,
  alternateEvidence: Record<string, unknown> | null,
): UnvalidatedEmail {
  return {
    outcome: 'unvalidated',
    email: candidate,
    validation: 'none',
    ...(alternateEvidence ? { evidence: alternateEvidence } : {}),
  };
}

/**
 * Kitt's verdict for one address. The shared `email_status` projection maps
 * only Kitt's `invalid` canonically and keeps `valid` / `valid-risky` as
 * unknown/hold with the raw verdict preserved (see
 * `packages/integrations/trykitt/docs.txt`). This waterfall opts in to Kitt's
 * own verdict: `valid` is valid, and `valid-risky` is treated like a finder's
 * `valid_catch_all`. Anything else stays unknown.
 */
function kittValidationStatus(execution: ValidationStatusResult): string {
  const status: unknown = execution.extractedValues?.email_status?.get();
  let raw: string | null = null;
  if (typeof status === 'string') {
    raw = status;
  } else if (status && typeof status === 'object' && !Array.isArray(status)) {
    const record = status as Record<string, unknown>;
    const provider =
      record.provider && typeof record.provider === 'object'
        ? (record.provider as Record<string, unknown>)
        : {};
    raw = stringOrNull(provider.raw_status) ?? stringOrNull(record.status);
  }
  switch (raw?.trim().toLowerCase()) {
    case 'valid':
    case 'ok': // MillionVerifier failover
      return 'valid';
    case 'valid-risky':
    case 'valid_catch_all':
    case 'catch_all': // MillionVerifier failover
      return 'valid_catch_all';
    case 'invalid':
    case 'disposable': // MillionVerifier failover
      return 'invalid';
    default:
      return 'unknown';
  }
}

function kittVerdictEmail(
  execution: ValidationStatusResult,
  candidate: string,
  row: Record<string, unknown>,
  alternateEvidence: Record<string, unknown> | null,
): string | Record<string, unknown> {
  const status = kittValidationStatus(execution);
  if (status === 'valid' || status === 'valid_catch_all') {
    return acceptedValidatedEmail(
      candidate,
      candidate,
      row,
      alternateEvidence,
      status === 'valid_catch_all',
    );
  }
  if (status === 'invalid') return emailValidationRejected(candidate, status);
  // Unknown is neither accepted nor rejected: keep the candidate on record
  // and let the waterfall continue.
  return {
    outcome: 'validation_uncertain',
    outcome_reason: 'validator_unknown',
    candidate_email: candidate,
    validation_status: status,
  };
}

function noValidEmailCandidate(
  candidate: unknown,
  row: Record<string, unknown>,
): boolean {
  if (
    isAcceptedAlternateEmail(candidate) ||
    isAcceptedCatchAllEmail(candidate)
  ) {
    return validEmailCandidate(candidate.email) === null;
  }
  const email = validEmailCandidate(candidate);
  return (
    email === null ||
    emailDomainMismatch(email, acceptedMailDomains(row)) !== null
  );
}

// ---------------------------------------------------------------------------
// Mail-domain resolution and MX gate.
//
// The five pattern guesses each pay a ZeroBounce validation. On a domain that
// receives no mail every one of them is wasted (run
// 20261009t155830-483-3ed929bc spent 12.58 of 15.87 credits this way), so the
// `mail_domain` step checks MX first, through DNS-over-HTTPS on `ctx.fetch`
// (free, no provider). With no MX it asks PDL's free company cleaner for the
// company's canonical domain and guesses there instead, or skips the patterns
// with an explicit `no_mx` attempt. A DNS failure is not a no-MX answer: the
// patterns then run exactly as before and the attempt says the check was
// inconclusive.
// ---------------------------------------------------------------------------

type MailDomainOutcome =
  | 'mx_found'
  | 'resolved_domain'
  | 'no_mx'
  | 'mx_check_inconclusive'
  | 'mx_check_skipped';

type MailDomainCheck = {
  outcome: MailDomainOutcome;
  domain: string;
  resolved_domain: string | null;
  /** Domain the pattern guesses use; null skips them (`no_mx`). */
  pattern_domain: string | null;
  /** Domains a finder hit may use without further evidence. */
  accepted_domains: string[];
  reason: string | null;
  company_lookup_error?: string;
  evidence?: Record<string, unknown>;
};

type MxLookup = { has_mx: boolean | null; reason: string | null };

type CompanyIdentity = {
  id: string | null;
  linkedin_url: string | null;
  website: string | null;
};

type CompanyLookup = {
  company: CompanyIdentity | null;
  error: string | null;
};

const MAIL_DOMAIN_OUTCOMES: readonly string[] = [
  'mx_found',
  'resolved_domain',
  'no_mx',
  'mx_check_inconclusive',
  'mx_check_skipped',
];

function mailDomainCheck(row: Record<string, unknown>): MailDomainCheck | null {
  const value = row.mail_domain;
  if (value === null || typeof value !== 'object' || Array.isArray(value)) {
    return null;
  }
  const record = value as Record<string, unknown>;
  if (!MAIL_DOMAIN_OUTCOMES.includes(String(record.outcome))) return null;
  return {
    ...(record as MailDomainCheck),
    accepted_domains: Array.isArray(record.accepted_domains)
      ? record.accepted_domains.filter(
          (domain): domain is string => typeof domain === 'string',
        )
      : [],
  };
}

/**
 * The pattern domain for this row, or the explicit `no_mx` attempt recorded
 * in place of a ZeroBounce call. Without a `mail_domain` result (an older
 * cached row) the input domain keeps today's behaviour.
 */
function patternDomainFor(
  row: PersonEmailState,
): string | Record<string, unknown> {
  const check = mailDomainCheck(row);
  if (check?.outcome === 'no_mx') {
    return {
      outcome: 'no_mx',
      domain: check.domain,
      resolved_domain: check.resolved_domain,
      reason: check.reason,
    };
  }
  return check?.pattern_domain ?? normalizePersonEmailInput(row).domain;
}

// RFC 2606 / 6761 names never carry MX. They only reach this play as
// synthetic fixture rows, where a DNS miss would wrongly disable the patterns.
function isReservedDomain(domain: string): boolean {
  return /\.(example|test|invalid|localhost)$/.test(domain);
}

/**
 * Read a DNS JSON answer (Cloudflare and Google share the format): true when an
 * MX record names a host, false on NXDOMAIN, a null MX (RFC 7505) or no MX
 * answer, null when the resolver could not answer.
 */
function mxVerdict(json: unknown): boolean | null {
  if (json === null || typeof json !== 'object' || Array.isArray(json)) {
    return null;
  }
  const response = json as Record<string, unknown>;
  if (response.Status === 3) return false;
  if (response.Status !== 0) return null;
  const answers = Array.isArray(response.Answer) ? response.Answer : [];
  return answers.some((answer) => {
    if (answer === null || typeof answer !== 'object') return false;
    const record = answer as Record<string, unknown>;
    if (record.type !== 15 || typeof record.data !== 'string') return false;
    const parts = record.data.trim().split(/\s+/);
    const exchange = parts[parts.length - 1] ?? '';
    return exchange !== '' && exchange !== '.';
  });
}

function errorMessage(error: unknown): string {
  return error instanceof Error ? error.message : String(error);
}

async function lookupMx(
  ctx: EmailWaterfallStepContext,
  domain: string,
): Promise<MxLookup> {
  if (typeof ctx.fetch !== 'function') {
    return { has_mx: null, reason: 'ctx.fetch is unavailable' };
  }
  const failures: string[] = [];
  // Keep these static call sites outside a loop so each durable key can only
  // represent its own provider request for this domain.
  try {
    const response = await ctx.fetch(
      'mail_domain_mx_cloudflare',
      `https://cloudflare-dns.com/dns-query?name=${domain}&type=MX`,
      { headers: { accept: 'application/dns-json' } },
      { staleAfterSeconds: 86_400 },
    );
    const verdict = mxVerdict(response.json);
    if (verdict !== null) return { has_mx: verdict, reason: null };
    failures.push('cloudflare: no DNS answer');
  } catch (error) {
    failures.push(
      `cloudflare: ${error instanceof CtxFetchHttpError ? `HTTP ${error.status}` : errorMessage(error)}`,
    );
  }
  try {
    const response = await ctx.fetch(
      'mail_domain_mx_google',
      `https://dns.google/resolve?name=${domain}&type=MX`,
      { headers: { accept: 'application/dns-json' } },
      { staleAfterSeconds: 86_400 },
    );
    const verdict = mxVerdict(response.json);
    if (verdict !== null) return { has_mx: verdict, reason: null };
    failures.push('google: no DNS answer');
  } catch (error) {
    failures.push(
      `google: ${error instanceof CtxFetchHttpError ? `HTTP ${error.status}` : errorMessage(error)}`,
    );
  }
  return { has_mx: null, reason: failures.join('; ') };
}

function companyIdentity(
  execution: ValidationStatusResult,
): CompanyIdentity | null {
  const raw = execution.toolResponse.rawV2;
  const record =
    raw !== null && typeof raw === 'object' && !Array.isArray(raw)
      ? (raw as Record<string, unknown>)
      : {};
  const data =
    record.data !== null &&
    typeof record.data === 'object' &&
    !Array.isArray(record.data)
      ? (record.data as Record<string, unknown>)
      : record;
  const linkedin = stringOrNull(data.linkedin_url);
  const company = {
    id: stringOrNull(data.id),
    linkedin_url: linkedin
      ? linkedin
          .toLowerCase()
          .replace(/^https?:\/\/(www\.)?/, '')
          .replace(/\/+$/, '')
      : null,
    website: normalizeDomain(data.website) || null,
  };
  return company.id || company.linkedin_url || company.website ? company : null;
}

// Company lookup supplies evidence; normalized provider failures are recorded
// as unavailable evidence. Billing, runtime and unknown failures remain fatal
// through the same classifier as the other waterfall legs.
async function lookupCompany(
  ctx: EmailWaterfallStepContext,
  by: 'website' | 'name',
  value: string,
  staleAfterSeconds: number,
): Promise<CompanyLookup> {
  try {
    const execution =
      by === 'website'
        ? await ctx.tools.execute({
            ...emailReadOptions(staleAfterSeconds),
            id: 'mail_domain_company_by_website',
            tool: 'peopledatalabs_company_clean',
            description: 'Resolve the company behind a domain (free).',
            input: { website: value },
            retry: {
              maximumAttempts: 3,
              initialIntervalMs: 1_000,
              maximumIntervalMs: 4_000,
            },
          })
        : await ctx.tools.execute({
            ...emailReadOptions(staleAfterSeconds),
            id: 'mail_domain_company_by_name',
            tool: 'peopledatalabs_company_clean',
            description: 'Resolve the company by name (free).',
            input: { name: value },
            retry: {
              maximumAttempts: 3,
              initialIntervalMs: 1_000,
              maximumIntervalMs: 4_000,
            },
          });
    return { company: companyIdentity(execution), error: null };
  } catch (error) {
    failedEmailLeg(error);
    return { company: null, error: errorMessage(error) };
  }
}

// ponytail: process-local memo keyed by run id, so batch rows on one domain
// share a single DNS/PDL lookup. Cleared wholesale past 5k keys; a resumed
// run in a new worker simply looks up again (each row's ctx.fetch receipt
// still makes replay deterministic).
const MAIL_DOMAIN_MEMO = new Map<string, Promise<unknown>>();

function memoized<T>(
  ctx: EmailWaterfallStepContext,
  key: string,
  load: () => Promise<T>,
): Promise<T> {
  const memoKey = `${ctx.run?.id ?? ''}\u0000${key}`;
  const existing = MAIL_DOMAIN_MEMO.get(memoKey);
  if (existing) return existing as Promise<T>;
  if (MAIL_DOMAIN_MEMO.size >= 5_000) MAIL_DOMAIN_MEMO.clear();
  const pending = load();
  MAIL_DOMAIN_MEMO.set(memoKey, pending);
  pending.catch(() => MAIL_DOMAIN_MEMO.delete(memoKey));
  return pending;
}

export function mxFor(ctx: EmailWaterfallStepContext, domain: string) {
  return memoized(ctx, `mx:${domain}`, () => lookupMx(ctx, domain));
}

function companyFor(
  ctx: EmailWaterfallStepContext,
  by: 'website' | 'name',
  value: string,
  staleAfterSeconds = 0,
) {
  return memoized(
    ctx,
    `company:${by}:${value.toLowerCase()}:${staleAfterSeconds}`,
    () => lookupCompany(ctx, by, value, staleAfterSeconds),
  );
}

// Mail-only aliases (silvprop.com for silversteinproperties.com) are nobody's
// website, so PDL cannot place them, and a parent's domain (paypal.com for
// Braintree) is a different PDL company. `domain_ownership_match` checks the
// free ownership signals (shared Microsoft 365 tenant, website redirect). Its
// completed results are reused org-wide for a week, so repeat domains across
// rows and runs cost no lookup.
const DOMAIN_OWNERSHIP_REUSE_SECONDS = 7 * 86_400;

async function lookupDomainOwnership(
  ctx: EmailWaterfallStepContext,
  expectedDomain: string,
  returnedDomain: string,
): Promise<Record<string, unknown> | null> {
  try {
    const execution = await ctx.tools.execute({
      staleAfterSeconds: DOMAIN_OWNERSHIP_REUSE_SECONDS,
      id: 'alternate_domain_ownership',
      tool: 'domain_ownership_match',
      description:
        'Check whether the found email domain belongs to the company (free).',
      input: { domain: expectedDomain, other_domain: returnedDomain },
      retry: {
        maximumAttempts: 3,
        initialIntervalMs: 1_000,
        maximumIntervalMs: 4_000,
      },
    });
    const raw = execution.toolResponse.rawV2;
    const result =
      raw !== null && typeof raw === 'object' && !Array.isArray(raw)
        ? (raw as Record<string, unknown>)
        : {};
    if (
      result.same_organization !== true ||
      (result.matched_on !== 'site_redirect' &&
        result.matched_on !== 'm365_tenant')
    ) {
      return null;
    }
    return {
      accepted: true,
      source: 'domain_ownership_match',
      matched_on: result.matched_on,
      domain: result.domain,
      other_domain: result.other_domain,
    };
  } catch (error) {
    // Unavailable evidence leaves the candidate rejected; fatal failures throw.
    failedEmailLeg(error);
    return null;
  }
}

function domainOwnershipEvidence(
  ctx: EmailWaterfallStepContext,
  expectedDomain: string,
  returnedDomain: string,
) {
  return memoized(ctx, `ownership:${expectedDomain}:${returnedDomain}`, () =>
    lookupDomainOwnership(ctx, expectedDomain, returnedDomain),
  );
}

async function resolveMailDomain(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
): Promise<MailDomainCheck> {
  const input = normalizePersonEmailInput(row);
  const domain = input.domain;
  const result = (
    outcome: MailDomainOutcome,
    fields: Partial<MailDomainCheck> = {},
  ): MailDomainCheck => ({
    outcome,
    domain,
    resolved_domain: null,
    pattern_domain: domain,
    accepted_domains: [domain],
    reason: null,
    ...fields,
  });
  if (!isLikelyDomain(domain)) {
    return result('mx_check_skipped', { reason: 'invalid_domain' });
  }
  if (allowsAnyEmailDomain(row)) {
    return result('mx_check_skipped', { reason: 'domain_check_any' });
  }
  if (isReservedDomain(domain)) {
    return result('mx_check_skipped', { reason: 'reserved_domain' });
  }
  const mx = await mxFor(ctx, domain);
  if (mx.has_mx === true) return result('mx_found');
  if (mx.has_mx === null) {
    return result('mx_check_inconclusive', { reason: mx.reason });
  }
  if (strictEmailDomain(row) || row.alternate_domains !== undefined) {
    return result('no_mx', {
      pattern_domain: null,
      reason: strictEmailDomain(row) ? 'strict_domain' : 'alternate_domains',
    });
  }

  // No MX on the input domain: look for the company's real mail domain.
  let lookup = await companyFor(ctx, 'website', domain, row.staleAfterSeconds);
  const lookupName = lookup.company?.website ? undefined : input.company_name;
  if (lookupName) {
    lookup = await companyFor(ctx, 'name', lookupName, row.staleAfterSeconds);
  }
  const resolved = lookup.company?.website ?? null;
  if (resolved && resolved !== domain && isLikelyDomain(resolved)) {
    const evidence = await alternateDomainEvidence(
      ctx,
      domain,
      resolved,
      row.staleAfterSeconds,
    );
    if (evidence.accepted === true) {
      return result('resolved_domain', {
        resolved_domain: resolved,
        pattern_domain: resolved,
        accepted_domains: [domain, resolved],
        evidence,
      });
    }
    return result('no_mx', {
      resolved_domain: resolved,
      pattern_domain: null,
      reason: stringOrNull(evidence.reason),
    });
  }
  return result('no_mx', {
    resolved_domain: resolved,
    pattern_domain: null,
    ...(lookup.error ? { company_lookup_error: lookup.error } : {}),
    reason: resolved
      ? resolved === domain
        ? 'company_domain_is_input_domain'
        : 'resolved_domain_has_no_mx'
      : lookup.error
        ? 'company_lookup_failed'
        : 'company_not_found',
  });
}

/** PDL maps both domains to the same company (same PDL id or LinkedIn URL). */
async function pdlCompanyEvidence(
  ctx: EmailWaterfallStepContext,
  expectedDomain: string,
  returnedDomain: string,
  staleAfterSeconds?: number,
): Promise<Record<string, unknown>> {
  const [expected, returned] = await Promise.all([
    companyFor(ctx, 'website', expectedDomain, staleAfterSeconds),
    companyFor(ctx, 'website', returnedDomain, staleAfterSeconds),
  ]);
  if (!expected.company || !returned.company) {
    const error = expected.error ?? returned.error;
    return error
      ? { accepted: false, reason: 'company_lookup_failed', error }
      : { accepted: false, reason: 'company_not_found' };
  }
  const sameId =
    expected.company.id !== null && expected.company.id === returned.company.id;
  const sameLinkedin =
    expected.company.linkedin_url !== null &&
    expected.company.linkedin_url === returned.company.linkedin_url;
  if (!sameId && !sameLinkedin) {
    return { accepted: false, reason: 'different_company' };
  }
  return {
    accepted: true,
    source: 'peopledatalabs_company_clean',
    matched_on: sameId ? 'pdl_id' : 'linkedin_url',
    pdl_company_id: returned.company.id,
    linkedin_url: returned.company.linkedin_url,
  };
}

/**
 * Evidence that a finder's different-domain hit belongs to the input company
 * (`domain_ownership_match`, else a PDL company match) and that the returned
 * domain receives mail. Returns why not, otherwise; a rejection keeps PDL's
 * reason.
 */
async function alternateDomainEvidence(
  ctx: EmailWaterfallStepContext,
  expectedDomain: string,
  returnedDomain: string,
  staleAfterSeconds?: number,
): Promise<Record<string, unknown>> {
  if (!isLikelyDomain(expectedDomain) || !isLikelyDomain(returnedDomain))
    return { accepted: false, reason: 'invalid_domain' };
  const evidence =
    (await domainOwnershipEvidence(ctx, expectedDomain, returnedDomain)) ??
    (await pdlCompanyEvidence(
      ctx,
      expectedDomain,
      returnedDomain,
      staleAfterSeconds,
    ));
  if (evidence.accepted !== true) return evidence;
  const mx = await mxFor(ctx, returnedDomain);
  if (mx.has_mx !== true) {
    return {
      accepted: false,
      reason: mx.has_mx === false ? 'no_mx' : 'mx_check_inconclusive',
    };
  }
  return evidence;
}

/**
 * Decide whether a finder candidate may be validated: on an accepted mail
 * domain it may; on another domain only with `alternateDomainEvidence`.
 * Otherwise the `domain_mismatch` attempt says which evidence was missing.
 */
export async function finderDomainCheck(
  ctx: EmailWaterfallStepContext,
  row: Record<string, unknown> & { staleAfterSeconds?: number },
  candidate: string,
): Promise<{
  mismatch: Record<string, unknown> | null;
  evidence: Record<string, unknown> | null;
}> {
  const mismatch = emailDomainMismatch(candidate, acceptedMailDomains(row));
  if (!mismatch) return { mismatch: null, evidence: null };
  if (strictEmailDomain(row) || row.alternate_domains !== undefined) {
    return {
      mismatch: {
        ...mismatch,
        alternate_domain_evidence: strictEmailDomain(row)
          ? 'strict_domain'
          : 'outside_alternate_domains',
      },
      evidence: null,
    };
  }
  const expectedDomain = normalizeDomain(row.domain);
  const returnedDomain = emailDomain(candidate);
  const evidence = await alternateDomainEvidence(
    ctx,
    expectedDomain,
    returnedDomain,
    row.staleAfterSeconds,
  );
  if (evidence.accepted === true) return { mismatch: null, evidence };
  return {
    mismatch: {
      ...mismatch,
      alternate_domain_evidence: evidence.reason,
      ...(evidence.error ? { alternate_domain_error: evidence.error } : {}),
    },
    evidence: null,
  };
}

function generatedEmail(parts: string[], domain: string): string | null {
  const local = parts.join('');
  if (!local || !isLikelyDomain(domain)) return null;
  const email = `${local}@${normalizeDomain(domain)}`;
  return isLikelyEmail(email) ? email : null;
}

function providerReady(row: PersonEmailState): boolean {
  const input = normalizePersonEmailInput(row);
  return Boolean(
    emailLocalName(input.first_name).length >= 2 &&
    emailLocalName(input.last_name).length >= 2 &&
    input.domain &&
    isLikelyDomain(input.domain),
  );
}

/**
 * Local mirror of Hunter's `parseHunterPersonName` contract.
 *
 * This inline prebuilt handler cannot import integration implementation values,
 * so keep the grammar and minimum-letter rule in sync with
 * `apps/deepline-api/src/lib/integrations/hunter/models_typebox.ts`.
 */
function hunterPersonNameReady(value: unknown): boolean {
  const name = trimmedString(value);
  if (!/^[\p{L}][\p{L}\s.''-]*$/u.test(name)) return false;
  return name.replace(/[^\p{L}]/gu, '').length >= 2;
}

function hunterReady(row: PersonEmailState): boolean {
  const input = normalizePersonEmailInput(row);
  return (
    providerReady(input) &&
    hunterPersonNameReady(input.first_name) &&
    hunterPersonNameReady(input.last_name)
  );
}

// ---------------------------------------------------------------------------
// Historical QE-first benchmark (292-row name + domain list, 2026-10).
// The current default runs QuickEnrich, then Kitt for its misses.
// The previous order (Hunter → LeadMagic → Datagma → Findymail → Icypeas →
// Prospeo → PDL → five pattern guesses, each hit checked by ZeroBounce at 0.28
// credits) spent 240 credits on 278 rows; ZeroBounce checks were ~112 of them,
// and PDL, the guesses, Findymail and Prospeo added no validated hits.
// quickenrich 0.06 credits/hit, 184/278 found; included on the Team plan
// kitt        0.07 credits/hit, misses free; found 86 of the 94 QuickEnrich
//             misses and returns its own verdict (valid / valid-risky)
// hunter      fallback for what both miss
// Kitt verify (0.03/result) agreed with ZeroBounce's send/no-send verdict on
// ~97% of 160 shared emails, so it is the default check (`validation`).
// The other finders are not in the default program; `personToEmailSteps`
// keeps the legacy order for explicit callers.
// ---------------------------------------------------------------------------

// Only the general waterfall records validation failures beside candidates.
// Starter phases keep propagating the same tool failures.
type EmailWaterfallStepDescriptor = {
  name: 'mail_domain' | (typeof EMAIL_SOURCE_FIELDS)[number];
  run: (
    ctx: EmailWaterfallStepContext,
    row: PersonEmailState,
    captureValidationFailure?: boolean,
  ) => Promise<unknown>;
  runIf?: (row: PersonEmailState) => boolean;
};

/**
 * Delegate to the shared attempt builder.
 *
 * This was a byte-for-byte reimplementation of `unavailableWaterfallAttempt`,
 * so every field added there silently skipped this waterfall. Keep one
 * implementation.
 */
/** Local mirror of `FAILURE_EXPLANATIONS` in `./waterfall-attempts`. */
const FAILURE_EXPLANATIONS: Record<string, string> = {
  UPSTREAM_BAD_INPUT:
    'The provider rejected the request payload as invalid. The same payload will fail again; the request needs fixing, not retrying.',
  UPSTREAM_NOT_FOUND:
    'The provider had no record for this identifier. This is a miss, not an outage.',
  PROVIDER_ACCOUNT_CAPACITY:
    'The provider account is out of capacity (credits or plan limit). The provider is reachable.',
  INTEGRATION_CREDENTIALS_MISSING:
    'No credentials are configured for this provider, so the call was never attempted.',
};

/**
 * Local mirror of `unavailableWaterfallAttempt` from `./waterfall-attempts`.
 *
 * Do NOT collapse this into an import. This file hosts an inline prebuilt
 * handler, and the extractor in `registry.ts` requires every value import in
 * such a file to come from `deepline`; a relative import fails the build with
 * "unsupported runtime import from deepline". The duplication is the cost of
 * the handler being self-contained. Keep the two in sync by hand — a field
 * added there and not here silently skips this waterfall.
 */
function providerUnavailableOutcome(error: unknown): Record<string, unknown> {
  const details =
    error !== null && typeof error === 'object'
      ? (error as Record<string, unknown>)
      : {};
  const unavailableOutcomeString = (value: unknown): string | null =>
    typeof value === 'string' && value.trim() ? value : null;
  const optionalNumber = (value: unknown): number | null =>
    typeof value === 'number' && Number.isFinite(value) ? value : null;
  const code = unavailableOutcomeString(details.code);

  return {
    status: 'unavailable',
    outcome: 'provider_unavailable',
    provider:
      unavailableOutcomeString(details.provider) ??
      unavailableOutcomeString(details.toolId),
    operation: unavailableOutcomeString(details.operation),
    code,
    category: unavailableOutcomeString(details.category),
    retryable: details.retryable === true,
    status_code: optionalNumber(details.statusCode),
    request_id: unavailableOutcomeString(details.requestId),
    retry_after_ms: optionalNumber(details.retryAfterMs),
    network_kind: unavailableOutcomeString(details.networkKind),
    network_scope: unavailableOutcomeString(details.networkScope),
    explanation: code ? (FAILURE_EXPLANATIONS[code] ?? null) : null,
  };
}

/**
 * Whether one leg's failure may be recorded and skipped instead of ending the
 * run. Besides the shared unavailable classes, a provider-side rejection of
 * this leg's payload (`UPSTREAM_BAD_INPUT`, e.g. a Prospeo 422) or a
 * provider-side not-found (`UPSTREAM_NOT_FOUND`) is one provider's verdict on
 * one row — the remaining providers in the waterfall may still accept it, so
 * the run continues and the attempt keeps the code and explanation.
 * Caller-originated validation, billing, and internal failures stay loud.
 */
function isNonFatalLegFailure(error: unknown): boolean {
  if (isProviderUnavailable(error)) return true;
  if (error === null || typeof error !== 'object') return false;
  const details = error as Record<string, unknown>;
  return (
    details.origin === 'provider' &&
    (details.code === 'UPSTREAM_BAD_INPUT' ||
      details.code === 'UPSTREAM_NOT_FOUND')
  );
}

async function runEmailWaterfallStep(
  run: () => Promise<unknown>,
): Promise<unknown> {
  try {
    return await run();
  } catch (error: unknown) {
    return failedEmailLeg(error);
  }
}

/**
 * Local mirror of `errorWaterfallAttempt` in `./waterfall-attempts` (see the
 * import-boundary note on `providerUnavailableOutcome`). It carries no email,
 * so the selectors never accept it.
 */
function providerErrorOutcome(error: unknown): Record<string, unknown> {
  const details =
    error !== null && typeof error === 'object'
      ? (error as Record<string, unknown>)
      : {};
  const errorOutcomeString = (value: unknown): string | null =>
    typeof value === 'string' && value.trim() ? value : null;
  return {
    status: 'error',
    outcome: 'provider_error',
    provider:
      errorOutcomeString(details.provider) ??
      errorOutcomeString(details.toolId),
    operation: errorOutcomeString(details.operation),
    code: errorOutcomeString(details.code),
    category: errorOutcomeString(details.category),
    status_code:
      typeof details.statusCode === 'number' &&
      Number.isFinite(details.statusCode)
        ? details.statusCode
        : null,
    request_id: errorOutcomeString(details.requestId),
    error: errorOutcomeString(details.message),
  };
}

/**
 * The `.catch` handler of every ZeroBounce and Kitt mailbox check. When that
 * verifier is unavailable or fails on its side (rate limit, outage, auth), the
 * same address is checked once with MillionVerifier and its verdict is read
 * like the primary's. Deepline's own rate limit on the primary's credential
 * fails over too. A bad address (`UPSTREAM_BAD_INPUT`/`UPSTREAM_NOT_FOUND`)
 * and other failures Deepline raises itself (billing, internal) are not
 * retried. If MillionVerifier is also down, the primary failure is rethrown
 * so the leg records it as before. The primary call stays written out at its call site,
 * so the play's tool list and per-stage ids are unchanged.
 */
function millionVerifierFailover(
  ctx: EmailWaterfallStepContext,
  email: string,
  staleAfterSeconds = 0,
) {
  return async (primaryError: unknown): Promise<ValidationStatusResult> => {
    if (!isVerifierFailure(primaryError)) throw primaryError;
    try {
      return await ctx.tools.execute({
        ...emailReadOptions(staleAfterSeconds),
        id: 'millionverifier_failover',
        tool: 'millionverifier_verify_email',
        description:
          'Verify the address with MillionVerifier when the primary verifier fails.',
        input: { email },
      });
    } catch (fallbackError: unknown) {
      if (!isVerifierFailure(fallbackError)) throw fallbackError;
      throw primaryError;
    }
  };
}

/**
 * Kitt's reason for an invalid verdict that comes from its identity check
 * rather than SMTP. On 2026-11-03 every Kitt rejection in a 300-row run had
 * it, and MillionVerifier rated 8 of 19 of those addresses ok, including
 * both whose real owner we knew.
 */
const KITT_IDENTITY_INVALID = 'invalid_identity_provider';

function kittReasonCode(execution: ValidationStatusResult): string | null {
  const raw = execution.toolResponse?.rawV2;
  return raw !== null && typeof raw === 'object' && !Array.isArray(raw)
    ? stringOrNull((raw as Record<string, unknown>).reasonCode)
    : null;
}

/**
 * A second opinion from MillionVerifier when Kitt could not decide
 * (`unknown`) or rejected the address on its identity check alone. An
 * unknown takes MillionVerifier's verdict, read like Kitt's. An identity
 * rejection is reversed only by an `ok`; a catch-all or any other answer
 * leaves it rejected. In a 2026-11-02 test MillionVerifier flagged none of
 * 19 real Microsoft-hosted addresses and all 10 invented ones, and it charges
 * nothing for unknown or catch-all answers. If it is unavailable, Kitt's
 * verdict stands.
 */
async function kittVerdictWithRecheck(
  ctx: EmailWaterfallStepContext,
  verdict: ValidationStatusResult,
  candidate: string,
  row: Record<string, unknown> & { staleAfterSeconds?: number },
  alternateEvidence: Record<string, unknown> | null,
): Promise<string | Record<string, unknown>> {
  const status = kittValidationStatus(verdict);
  const identityRejection =
    status === 'invalid' && kittReasonCode(verdict) === KITT_IDENTITY_INVALID;
  // Kitt's verdict when it stands. An identity rejection keeps its reason, so
  // a second finder's agreement can overrule it (an SMTP rejection never is).
  const kittVerdict = () => {
    const result = kittVerdictEmail(verdict, candidate, row, alternateEvidence);
    return identityRejection &&
      typeof result === 'object' &&
      result.outcome === 'validation_rejected'
      ? { ...result, rejection_reason: KITT_IDENTITY_INVALID }
      : result;
  };
  if (
    (status !== 'unknown' && !identityRejection) ||
    // MillionVerifier already answered as failover for a failed Kitt call.
    verdict._metadata?.toolId === 'millionverifier_verify_email'
  ) {
    return kittVerdict();
  }
  let recheck: ValidationStatusResult;
  try {
    recheck = await ctx.tools.execute({
      ...emailReadOptions(row.staleAfterSeconds ?? 0),
      id: 'millionverifier_recheck',
      tool: 'millionverifier_verify_email',
      description:
        'Recheck with MillionVerifier an address Kitt could not verify or rejected on identity alone.',
      input: { email: candidate },
      retry: {
        maximumAttempts: 3,
        initialIntervalMs: 1_000,
        maximumIntervalMs: 4_000,
      },
    });
  } catch (error: unknown) {
    if (!isVerifierFailure(error)) throw error;
    return kittVerdict();
  }
  if (identityRejection && kittValidationStatus(recheck) !== 'valid') {
    return kittVerdict();
  }
  return kittVerdictEmail(recheck, candidate, row, alternateEvidence);
}

function isVerifierFailure(error: unknown): boolean {
  if (error === null || typeof error !== 'object') return false;
  const details = error as Record<string, unknown>;
  // Deepline's own throttle on a shared credential means the verifier was
  // never called, and MillionVerifier has its own budget: on 2026-11-02 such
  // throttling dropped candidates that Kitt verified once called directly.
  // Other failures Deepline raises (billing, internal) are not the verifier
  // being down and stay loud.
  if (details.origin === 'deepline') return details.category === 'rate_limit';
  if (isProviderUnavailable(error)) return true;
  return (
    details.origin === 'provider' &&
    details.code !== 'UPSTREAM_BAD_INPUT' &&
    details.code !== 'UPSTREAM_NOT_FOUND'
  );
}

/**
 * A finder or ZeroBounce call in one leg threw. Unavailable providers and
 * provider-side payload/not-found rejections keep their existing outcome. Any
 * other failure attributed to the provider (`ToolExecutionError.origin ===
 * 'provider'`, duck-typed across SDK copies, mirroring
 * `isProviderAttemptError`) becomes a `provider_error` attempt and the
 * waterfall continues. Caller-input, Deepline-origin (billing, internal),
 * unknown-origin and non-tool exceptions stay loud.
 */
function failedEmailLeg(error: unknown): Record<string, unknown> {
  if (isNonFatalLegFailure(error)) return providerUnavailableOutcome(error);
  if (
    error instanceof Error &&
    (error as { origin?: unknown }).origin === 'provider'
  ) {
    return providerErrorOutcome(error);
  }
  throw error;
}

async function runPatternFirstAt(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const patternDomain = patternDomainFor(row);
  if (typeof patternDomain !== 'string') return patternDomain;
  const candidate = generatedEmail(
    [emailLocalName(input.first_name)],
    patternDomain,
  );
  if (!candidate) return null;
  try {
    const raw = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'pattern_first_at',
        tool: 'zerobounce_validate',
        description: 'pattern_first_at',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(raw, candidate, row, null, 'pattern_guess');
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runPatternFlast(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const first = emailLocalName(input.first_name);
  const last = emailLocalName(input.last_name);
  const patternDomain = patternDomainFor(row);
  if (typeof patternDomain !== 'string') return patternDomain;
  const candidate = generatedEmail([first.slice(0, 1), last], patternDomain);
  if (!candidate) return null;
  try {
    const raw = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'pattern_flast',
        tool: 'zerobounce_validate',
        description: 'pattern_flast',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(raw, candidate, row, null, 'pattern_guess');
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runPatternFirstDotLast(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const first = emailLocalName(input.first_name);
  const last = emailLocalName(input.last_name);
  const patternDomain = patternDomainFor(row);
  if (typeof patternDomain !== 'string') return patternDomain;
  const candidate = generatedEmail([first, '.', last], patternDomain);
  if (!candidate) return null;
  try {
    const raw = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'pattern_first_dot_last',
        tool: 'zerobounce_validate',
        description: 'pattern_first_dot_last',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(raw, candidate, row, null, 'pattern_guess');
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runPatternFirstl(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const first = emailLocalName(input.first_name);
  const last = emailLocalName(input.last_name);
  const patternDomain = patternDomainFor(row);
  if (typeof patternDomain !== 'string') return patternDomain;
  const candidate = generatedEmail([first, last.slice(0, 1)], patternDomain);
  if (!candidate) return null;
  try {
    const raw = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'pattern_firstl',
        tool: 'zerobounce_validate',
        description: 'pattern_firstl',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(raw, candidate, row, null, 'pattern_guess');
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runPatternFirstlast(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const first = emailLocalName(input.first_name);
  const last = emailLocalName(input.last_name);
  const patternDomain = patternDomainFor(row);
  if (typeof patternDomain !== 'string') return patternDomain;
  const candidate = generatedEmail([first, last], patternDomain);
  if (!candidate) return null;
  try {
    const raw = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'pattern_firstlast',
        tool: 'zerobounce_validate',
        description: 'pattern_firstlast',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(raw, candidate, row, null, 'pattern_guess');
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runHunterEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'hunter_email',
    tool: 'hunter_email_finder',
    description: 'hunter_email',
    input: {
      first_name: input.first_name,
      last_name: input.last_name,
      domain: input.domain,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues.email?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'hunter_email_validation',
        tool: 'zerobounce_validate',
        description: 'hunter_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

/**
 * Hunter in the default waterfall, checked by the selected `validation`.
 * Legacy programs keep `runHunterEmail` (always ZeroBounce) so their static
 * graphs do not grow a Kitt branch they never take.
 */
async function runHunterEmailWithValidation(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  validation: EmailValidationMode,
  captureValidationFailure = false,
  savedAlternate?: unknown,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const staleAfterSeconds = row.staleAfterSeconds ?? 0;
  const raw = await ctx.tools.execute({
    ...emailReadOptions(staleAfterSeconds),
    id: 'hunter_email',
    tool: 'hunter_email_finder',
    description: 'hunter_email',
    input: {
      first_name: input.first_name,
      last_name: input.last_name,
      domain: input.domain,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues.email?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  const earlierVerdict = reuseEarlierVerdict(
    row,
    candidate,
    'hunter_email',
    domainCheck.evidence,
    savedAlternate,
  );
  if (earlierVerdict) return earlierVerdict;
  try {
    if (validation === 'none') {
      return unvalidatedEmail(candidate, domainCheck.evidence);
    }
    if (validation === 'kitt') {
      const verdict = await ctx.tools
        .execute({
          ...emailReadOptions(staleAfterSeconds),
          id: 'hunter_email_kitt_validation',
          tool: 'trykitt_verify_email',
          description: 'hunter_email_kitt_validation',
          input: { email: candidate, realtime: true },
        })
        .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds));
      return await kittVerdictWithRecheck(
        ctx,
        verdict,
        candidate,
        row,
        domainCheck.evidence,
      );
    }
    const zerobounce = await ctx.tools
      .execute({
        ...emailReadOptions(staleAfterSeconds),
        id: 'hunter_email_validation',
        tool: 'zerobounce_validate',
        description: 'hunter_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds));
    return validatedEmail(zerobounce, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

/**
 * Findymail for the default fallback stage, checked with the selected
 * `validation` like Hunter. The legacy order's `runFindymailEmail` keeps its
 * ZeroBounce check.
 */
async function runFindymailEmailWithValidation(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  validation: EmailValidationMode,
  captureValidationFailure = false,
  savedAlternate?: unknown,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const staleAfterSeconds = row.staleAfterSeconds ?? 0;
  const raw = await ctx.tools.execute({
    ...emailReadOptions(staleAfterSeconds),
    id: 'findymail_email',
    tool: 'findymail_find_from_name',
    description: 'Find an email with Findymail.',
    input: {
      name: `${input.first_name} ${input.last_name}`,
      domain: input.domain,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const ev = raw.extractedValues as Record<
    string,
    { get(): unknown } | undefined
  >;
  const candidate = validEmailCandidate(ev['email']?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  const earlierVerdict = reuseEarlierVerdict(
    row,
    candidate,
    'findymail_email',
    domainCheck.evidence,
    savedAlternate,
  );
  if (earlierVerdict) return earlierVerdict;
  try {
    if (validation === 'none') {
      return unvalidatedEmail(candidate, domainCheck.evidence);
    }
    if (validation === 'kitt') {
      const verdict = await ctx.tools
        .execute({
          ...emailReadOptions(staleAfterSeconds),
          id: 'findymail_email_kitt_validation',
          tool: 'trykitt_verify_email',
          description: 'Verify the Findymail email with Kitt.',
          input: { email: candidate, realtime: true },
        })
        .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds));
      return await kittVerdictWithRecheck(
        ctx,
        verdict,
        candidate,
        row,
        domainCheck.evidence,
      );
    }
    const zerobounce = await ctx.tools
      .execute({
        ...emailReadOptions(staleAfterSeconds),
        id: 'findymail_email_validation',
        tool: 'zerobounce_validate',
        description: 'findymail_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds));
    return validatedEmail(zerobounce, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

/**
 * QuickEnrich remains available to every workspace. Billing decides at charge
 * time whether a call is included or paid. Its mailbox check is
 * never part of that inclusion.
 */
async function runQuickEnrichEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  // `millionverifier` is internal to the onboarding starters, not an input
  // the public waterfall accepts.
  validation: EmailValidationMode | 'millionverifier',
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const staleAfterSeconds = row.staleAfterSeconds ?? 0;
  const raw = await ctx.tools.execute({
    ...emailReadOptions(staleAfterSeconds),
    id: 'quickenrich_email',
    tool: 'quickenrich_employee_email_enrich',
    description: 'Find an email with QuickEnrich.',
    input: {
      first_name: input.first_name,
      last_name: input.last_name,
      company_url: input.domain,
      ...(input.linkedin_url ? { linkedin_url: input.linkedin_url } : {}),
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues.email?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  const earlierVerdict = reuseEarlierVerdict(
    row,
    candidate,
    'quickenrich_email',
    domainCheck.evidence,
  );
  if (earlierVerdict) return earlierVerdict;
  if (validation === 'none') {
    return unvalidatedEmail(candidate, domainCheck.evidence);
  }
  try {
    if (validation === 'millionverifier') {
      const verdict = await ctx.tools.execute({
        ...emailReadOptions(staleAfterSeconds),
        id: 'quickenrich_email_millionverifier_validation',
        tool: 'millionverifier_verify_email',
        description: 'Verify the QuickEnrich email with MillionVerifier.',
        input: { email: candidate },
        retry: {
          maximumAttempts: 3,
          initialIntervalMs: 1_000,
          maximumIntervalMs: 4_000,
        },
      });
      return validatedEmail(verdict, candidate, row, domainCheck.evidence);
    }
    if (validation === 'kitt') {
      const verdict = await ctx.tools
        .execute({
          ...emailReadOptions(staleAfterSeconds),
          id: 'quickenrich_email_kitt_validation',
          tool: 'trykitt_verify_email',
          description: 'Verify the QuickEnrich email with Kitt.',
          input: { email: candidate, realtime: true },
        })
        .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds));
      return await kittVerdictWithRecheck(
        ctx,
        verdict,
        candidate,
        row,
        domainCheck.evidence,
      );
    }
    const zerobounce = await ctx.tools
      .execute({
        ...emailReadOptions(staleAfterSeconds),
        id: 'quickenrich_email_validation',
        tool: 'zerobounce_validate',
        description: 'Validate the QuickEnrich email.',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds));
    return validatedEmail(zerobounce, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

/** Kitt accepts only an absolute profile URL; anything else is omitted. */
function kittLinkedinUrl(value: string | undefined): string | null {
  if (!value || !/^https?:\/\//i.test(value)) return null;
  try {
    return new URL(value).toString();
  } catch {
    return null;
  }
}

/**
 * Kitt finds and verifies in one call, so its own verdict decides the hit
 * (see `kittVerdictEmail`) unless the caller asked for ZeroBounce. A miss is
 * free.
 */
async function runKittEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  validation: EmailValidationMode,
  captureValidationFailure = false,
  savedAlternate?: unknown,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const staleAfterSeconds = row.staleAfterSeconds ?? 0;
  const linkedinUrl = kittLinkedinUrl(input.linkedin_url);
  const raw = await ctx.tools.execute({
    ...emailReadOptions(staleAfterSeconds),
    id: 'trykitt_email',
    tool: 'trykitt_find_email',
    description: 'Find an email with Kitt.',
    input: {
      fullName: `${input.first_name} ${input.last_name}`,
      domain: input.domain,
      realtime: true,
      ...(linkedinUrl ? { linkedinStandardProfileURL: linkedinUrl } : {}),
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues.email?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  const earlierVerdict = reuseEarlierVerdict(
    row,
    candidate,
    'trykitt_email',
    domainCheck.evidence,
    savedAlternate,
  );
  if (earlierVerdict) return earlierVerdict;
  if (validation === 'none') {
    return kittVerdictEmail(raw, candidate, row, domainCheck.evidence);
  }
  if (validation === 'kitt') {
    return kittVerdictWithRecheck(
      ctx,
      raw,
      candidate,
      row,
      domainCheck.evidence,
    );
  }
  try {
    const zerobounce = await ctx.tools
      .execute({
        ...emailReadOptions(staleAfterSeconds),
        id: 'trykitt_email_validation',
        tool: 'zerobounce_validate',
        description: 'trykitt_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds));
    return validatedEmail(zerobounce, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runLeadmagicEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'leadmagic_email',
    tool: 'leadmagic_email_finder',
    description: 'leadmagic_email',
    input: {
      first_name: input.first_name,
      last_name: input.last_name,
      domain: input.domain,
      company_domain: input.domain,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues.email?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'leadmagic_email_validation_after_finder',
        tool: 'zerobounce_validate',
        description: 'leadmagic_email_validation_after_finder',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runDatagmaEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'datagma_email',
    tool: 'datagma_find_email',
    description: 'datagma_email',
    input: {
      firstName: input.first_name,
      lastName: input.last_name,
      companyDomain: input.domain,
      ...(input.company_name ? { companyName: input.company_name } : {}),
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const ev = raw.extractedValues as Record<
    string,
    { get(): unknown } | undefined
  >;
  const status = validationStatus(raw);
  const rawCandidate = validEmailCandidate(ev['email']?.get());
  // Use the integration's normalized verdict, including upstream "verified".
  if (status && status !== 'valid' && !status.startsWith('valid')) {
    return rawCandidate
      ? emailValidationRejected(rawCandidate, status)
      : noResultOutcome();
  }
  const candidate = rawCandidate;
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'datagma_email_validation',
        tool: 'zerobounce_validate',
        description: 'datagma_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runFindymailEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'findymail_email',
    tool: 'findymail_find_from_name',
    description: 'findymail_email',
    input: {
      name: `${input.first_name} ${input.last_name}`,
      domain: input.domain,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  // findymail result path: result.data.contact.email
  const ev = raw.extractedValues as Record<
    string,
    { get(): unknown } | undefined
  >;
  const candidate = validEmailCandidate(ev['email']?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'findymail_email_validation',
        tool: 'zerobounce_validate',
        description: 'findymail_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runIcypeasEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'icypeas_email',
    tool: 'icypeas_email_search',
    description: 'icypeas_email',
    input: {
      firstname: input.first_name,
      lastname: input.last_name,
      domainOrCompany: input.domain,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues.email?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'icypeas_email_validation',
        tool: 'zerobounce_validate',
        description: 'icypeas_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

/** An opaque member-id profile URL (`/in/ACwAA…`), as Sales Navigator-style searches return. */
function isMemberIdProfileUrl(url: string): boolean {
  const slug = url.match(/\/in\/([^/?#]+)/i)?.[1];
  return slug ? /^AC[ow]AA/.test(slug) : false;
}

async function runProspeoVerifiedEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'prospeo_verified_email',
    tool: 'prospeo_enrich_person',
    description: 'prospeo_verified_email',
    input: {
      first_name: input.first_name,
      last_name: input.last_name,
      // Prospeo's minimum is name + company OR a public LinkedIn URL. It
      // rejects any request carrying an opaque member-id URL (`/in/ACwAA…`),
      // even beside a name and company, so leave that URL out.
      ...(input.linkedin_url && !isMemberIdProfileUrl(input.linkedin_url)
        ? { linkedin_url: input.linkedin_url }
        : {}),
      company_website: input.domain,
      only_verified_email: true,
      enrich_mobile: false,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues.email?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'prospeo_email_validation',
        tool: 'zerobounce_validate',
        description: 'prospeo_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runPdlEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'pdl_email',
    tool: 'peopledatalabs_enrich_contact',
    description:
      'Find a work email with PDL; require work_email for a billable match.',
    input: {
      first_name: input.first_name,
      last_name: input.last_name,
      domain: input.domain,
      required: 'work_email',
      min_likelihood: 6,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues.email?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'pdl_email_validation',
        tool: 'zerobounce_validate',
        description: 'Validate the work email returned by PDL.',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runNativeEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'native_email',
    tool: 'deepline_native_enrich_contact',
    description: 'native_email',
    input: {
      first_name: input.first_name,
      last_name: input.last_name,
      domain: input.domain,
      ...(input.linkedin_url ? { linkedin: input.linkedin_url } : {}),
      include_phones: false,
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const candidate = validEmailCandidate(raw.extractedValues['email']?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'native_email_validation',
        tool: 'zerobounce_validate',
        description: 'native_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runFullenrichEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'fullenrich_email',
    tool: 'fullenrich_bulk_enrich',
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
    description: 'fullenrich_email',
    input: {
      name: `wf-${input.first_name}-${input.last_name}`,
      data: [
        {
          first_name: input.first_name,
          last_name: input.last_name,
          domain: input.domain,
          enrich_fields: ['contact.emails'],
          ...(input.linkedin_url ? { linkedin_url: input.linkedin_url } : {}),
        },
      ],
    },
  });
  const ev = raw.extractedValues as Record<
    string,
    { get(): unknown } | undefined
  >;
  const candidate = validEmailCandidate(ev['email']?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'fullenrich_email_validation',
        tool: 'zerobounce_validate',
        description: 'fullenrich_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

async function runContactoutEmail(
  ctx: EmailWaterfallStepContext,
  row: PersonEmailState,
  captureValidationFailure = false,
): Promise<unknown> {
  const input = normalizePersonEmailInput(row);
  const raw = await ctx.tools.execute({
    staleAfterSeconds: 0,
    id: 'contactout_email',
    tool: 'contactout_enrich_person',
    description: 'contactout_email',
    input: {
      first_name: input.first_name,
      last_name: input.last_name,
      company_domain: input.domain,
      ...(input.linkedin_url ? { linkedin_url: input.linkedin_url } : {}),
      include: ['work_email'],
    },
    retry: {
      maximumAttempts: 3,
      initialIntervalMs: 1_000,
      maximumIntervalMs: 4_000,
    },
  });
  const ev = raw.extractedValues as Record<
    string,
    { get(): unknown } | undefined
  >;
  const workEmail = ev['work_email']?.get();
  const workEmailCandidate = validEmailCandidate(workEmail);
  if (workEmailCandidate) {
    const domainCheck = await finderDomainCheck(ctx, row, workEmailCandidate);
    if (domainCheck.mismatch) return domainCheck.mismatch;
    try {
      const validation = await ctx.tools
        .execute({
          staleAfterSeconds: 0,
          id: 'contactout_email_validation',
          tool: 'zerobounce_validate',
          description: 'contactout_email_validation',
          input: { email: workEmailCandidate },
        })
        .catch(millionVerifierFailover(ctx, workEmailCandidate));
      return validatedEmail(
        validation,
        workEmailCandidate,
        row,
        domainCheck.evidence,
      );
    } catch (error: unknown) {
      if (!captureValidationFailure) throw error;
      return { ...failedEmailLeg(error), candidate_email: workEmailCandidate };
    }
  }
  const emails = ev['emails']?.get();
  if (Array.isArray(emails)) {
    const work = emails.find(isWorkEmailCandidate);
    const workCandidate = validEmailCandidate(work?.email);
    if (workCandidate) {
      const domainCheck = await finderDomainCheck(ctx, row, workCandidate);
      if (domainCheck.mismatch) return domainCheck.mismatch;
      try {
        const validation = await ctx.tools
          .execute({
            staleAfterSeconds: 0,
            id: 'contactout_email_validation',
            tool: 'zerobounce_validate',
            description: 'contactout_email_validation',
            input: { email: workCandidate },
          })
          .catch(millionVerifierFailover(ctx, workCandidate));
        return validatedEmail(
          validation,
          workCandidate,
          row,
          domainCheck.evidence,
        );
      } catch (error: unknown) {
        if (!captureValidationFailure) throw error;
        return { ...failedEmailLeg(error), candidate_email: workCandidate };
      }
    }
    const firstCandidate = validEmailCandidate(
      typeof emails[0] === 'string'
        ? emails[0]
        : isEmailCandidate(emails[0])
          ? emails[0].email
          : null,
    );
    if (firstCandidate) {
      const domainCheck = await finderDomainCheck(ctx, row, firstCandidate);
      if (domainCheck.mismatch) return domainCheck.mismatch;
      try {
        const validation = await ctx.tools
          .execute({
            staleAfterSeconds: 0,
            id: 'contactout_email_validation',
            tool: 'zerobounce_validate',
            description: 'contactout_email_validation',
            input: { email: firstCandidate },
          })
          .catch(millionVerifierFailover(ctx, firstCandidate));
        return validatedEmail(
          validation,
          firstCandidate,
          row,
          domainCheck.evidence,
        );
      } catch (error: unknown) {
        if (!captureValidationFailure) throw error;
        return { ...failedEmailLeg(error), candidate_email: firstCandidate };
      }
    }
  }
  const candidate = validEmailCandidate(ev['email']?.get());
  if (!candidate) return noResultOutcome();
  const domainCheck = await finderDomainCheck(ctx, row, candidate);
  if (domainCheck.mismatch) return domainCheck.mismatch;
  try {
    const validation = await ctx.tools
      .execute({
        staleAfterSeconds: 0,
        id: 'contactout_email_validation',
        tool: 'zerobounce_validate',
        description: 'contactout_email_validation',
        input: { email: candidate },
      })
      .catch(millionVerifierFailover(ctx, candidate));
    return validatedEmail(validation, candidate, row, domainCheck.evidence);
  } catch (error: unknown) {
    if (!captureValidationFailure) throw error;
    return { ...failedEmailLeg(error), candidate_email: candidate };
  }
}

const PATTERN_FIELDS = [
  'pattern_first_at',
  'pattern_flast',
  'pattern_first_dot_last',
  'pattern_firstl',
  'pattern_firstlast',
] as const;

/**
 * A catch-all domain accepts every address, so once one guess comes back
 * catch-all the remaining guesses on that domain would each pay for the same
 * uncertain answer. Stop guessing.
 */
function catchAllPatternGuessSeen(row: PersonEmailState): boolean {
  return PATTERN_FIELDS.some((field) => {
    const value = row[field];
    return (
      value !== null &&
      typeof value === 'object' &&
      (value as Record<string, unknown>).outcome === 'validation_uncertain' &&
      (value as Record<string, unknown>).outcome_reason ===
        'catch_all_pattern_guess'
    );
  });
}

function patternGuessReady(row: PersonEmailState): boolean {
  return (
    emailFromPersonEmailState(row) === null && !catchAllPatternGuessSeen(row)
  );
}

const PERSON_TO_EMAIL_STEP_DESCRIPTORS: readonly EmailWaterfallStepDescriptor[] =
  [
    {
      name: 'mail_domain',
      run: resolveMailDomain,
    },
    {
      name: 'hunter_email',
      run: runHunterEmail,
      runIf: (row: PersonEmailState) => hunterReady(row),
    },
    {
      name: 'leadmagic_email',
      run: runLeadmagicEmail,
      runIf: (row: PersonEmailState) =>
        providerReady(row) && noValidEmailCandidate(row.hunter_email, row),
    },
    {
      name: 'datagma_email',
      run: runDatagmaEmail,
      runIf: (row: PersonEmailState) =>
        providerReady(row) &&
        noValidEmailCandidate(row.hunter_email, row) &&
        noValidEmailCandidate(row.leadmagic_email, row),
    },
    {
      name: 'findymail_email',
      run: runFindymailEmail,
      runIf: (row: PersonEmailState) =>
        providerReady(row) &&
        noValidEmailCandidate(row.hunter_email, row) &&
        noValidEmailCandidate(row.leadmagic_email, row) &&
        noValidEmailCandidate(row.datagma_email, row),
    },
    {
      name: 'icypeas_email',
      run: runIcypeasEmail,
      runIf: (row: PersonEmailState) =>
        providerReady(row) &&
        noValidEmailCandidate(row.hunter_email, row) &&
        noValidEmailCandidate(row.leadmagic_email, row) &&
        noValidEmailCandidate(row.datagma_email, row) &&
        noValidEmailCandidate(row.findymail_email, row),
    },
    {
      name: 'prospeo_verified_email',
      run: runProspeoVerifiedEmail,
      runIf: (row: PersonEmailState) =>
        providerReady(row) &&
        noValidEmailCandidate(row.hunter_email, row) &&
        noValidEmailCandidate(row.leadmagic_email, row) &&
        noValidEmailCandidate(row.datagma_email, row) &&
        noValidEmailCandidate(row.findymail_email, row) &&
        noValidEmailCandidate(row.icypeas_email, row),
    },
    {
      name: 'native_email',
      run: runNativeEmail,
      runIf: () => false,
    },
    {
      name: 'fullenrich_email',
      run: runFullenrichEmail,
      runIf: () => false,
    },
    {
      name: 'contactout_email',
      run: runContactoutEmail,
      runIf: () => false,
    },
    {
      name: 'pdl_email',
      run: runPdlEmail,
      runIf: (row: PersonEmailState) =>
        providerReady(row) &&
        noValidEmailCandidate(row.hunter_email, row) &&
        noValidEmailCandidate(row.leadmagic_email, row) &&
        noValidEmailCandidate(row.datagma_email, row) &&
        noValidEmailCandidate(row.findymail_email, row) &&
        noValidEmailCandidate(row.icypeas_email, row) &&
        noValidEmailCandidate(row.prospeo_verified_email, row) &&
        noValidEmailCandidate(row.native_email, row) &&
        noValidEmailCandidate(row.fullenrich_email, row) &&
        noValidEmailCandidate(row.contactout_email, row),
    },
    {
      name: 'pattern_first_at',
      run: runPatternFirstAt,
      runIf: (row: PersonEmailState) => patternGuessReady(row),
    },
    {
      name: 'pattern_flast',
      run: runPatternFlast,
      runIf: (row: PersonEmailState) => patternGuessReady(row),
    },
    {
      name: 'pattern_first_dot_last',
      run: runPatternFirstDotLast,
      runIf: (row: PersonEmailState) => patternGuessReady(row),
    },
    {
      name: 'pattern_firstl',
      run: runPatternFirstl,
      runIf: (row: PersonEmailState) => patternGuessReady(row),
    },
    {
      name: 'pattern_firstlast',
      run: runPatternFirstlast,
      runIf: (row: PersonEmailState) =>
        providerReady(row) && patternGuessReady(row),
    },
  ] as const;

function personEmailStepRunIf(
  name: EmailWaterfallStepDescriptor['name'],
): (row: PersonEmailState) => boolean {
  const descriptor = PERSON_TO_EMAIL_STEP_DESCRIPTORS.find(
    (candidate) => candidate.name === name,
  );
  return (row) => descriptor?.runIf?.(row) ?? true;
}

export function personToEmailSteps<T extends PersonEmailWaterfallInput>() {
  // Keep the program statically visible so preflight, share pages, and sheet
  // contracts retain the real provider waterfall. Each leg records its own
  // provider failure (see failedEmailLeg); non-provider errors fail the run.
  return steps<T>()
    .step(
      'mail_domain',
      async (row, ctx) => {
        try {
          return await resolveMailDomain(ctx, row);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: () => true },
    )
    .step(
      'hunter_email',
      async (row, ctx) => {
        try {
          return await runHunterEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('hunter_email') },
    )
    .step(
      'leadmagic_email',
      async (row, ctx) => {
        try {
          return await runLeadmagicEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('leadmagic_email') },
    )
    .step(
      'datagma_email',
      async (row, ctx) => {
        try {
          return await runDatagmaEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('datagma_email') },
    )
    .step(
      'findymail_email',
      async (row, ctx) => {
        try {
          return await runFindymailEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('findymail_email') },
    )
    .step(
      'icypeas_email',
      async (row, ctx) => {
        try {
          return await runIcypeasEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('icypeas_email') },
    )
    .step(
      'prospeo_verified_email',
      async (row, ctx) => {
        try {
          return await runProspeoVerifiedEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      {
        staleAfterSeconds: 0,
        runIf: personEmailStepRunIf('prospeo_verified_email'),
      },
    )
    .step(
      'native_email',
      async (row, ctx) => {
        try {
          return await runNativeEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: () => false },
    )
    .step(
      'fullenrich_email',
      async (row, ctx) => {
        try {
          return await runFullenrichEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: () => false },
    )
    .step(
      'contactout_email',
      async (row, ctx) => {
        try {
          return await runContactoutEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: () => false },
    )
    .step(
      'pdl_email',
      async (row, ctx) => {
        try {
          return await runPdlEmail(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('pdl_email') },
    )
    .step(
      'pattern_first_at',
      async (row, ctx) => {
        try {
          return await runPatternFirstAt(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('pattern_first_at') },
    )
    .step(
      'pattern_flast',
      async (row, ctx) => {
        try {
          return await runPatternFlast(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('pattern_flast') },
    )
    .step(
      'pattern_first_dot_last',
      async (row, ctx) => {
        try {
          return await runPatternFirstDotLast(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      {
        staleAfterSeconds: 0,
        runIf: personEmailStepRunIf('pattern_first_dot_last'),
      },
    )
    .step(
      'pattern_firstl',
      async (row, ctx) => {
        try {
          return await runPatternFirstl(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0, runIf: personEmailStepRunIf('pattern_firstl') },
    )
    .step(
      'pattern_firstlast',
      async (row, ctx) => {
        try {
          return await runPatternFirstlast(ctx, row, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      {
        staleAfterSeconds: 0,
        runIf: personEmailStepRunIf('pattern_firstlast'),
      },
    )
    .return((row) => emailResultFromPersonEmailState(row));
}

/** Execute one independent waterfall with ordinary TypeScript control flow. */
export async function runPersonToEmailWaterfall(
  ctx: DeeplinePlayRuntimeContext,
  input: PersonEmailWaterfallInput,
): Promise<EmailWaterfallResult> {
  const row: PersonEmailState = { ...input };
  for (const descriptor of PERSON_TO_EMAIL_STEP_DESCRIPTORS) {
    row[descriptor.name] =
      !descriptor.runIf || descriptor.runIf(row)
        ? await runEmailWaterfallStep(() => descriptor.run(ctx, row, true))
        : null;
  }
  return emailResultFromPersonEmailState(row);
}

/**
 * Resolve only mailbox-validated patterns before launching deeper finders.
 * Keep calls statically visible: descriptor.run loops currently lose provider
 * attribution in the authoring graph. Unlike the general waterfall, starter
 * phases deliberately propagate tool failures instead of recording a miss.
 */
export async function runPersonToEmailPatterns(
  ctx: DeeplinePlayRuntimeContext,
  input: PersonEmailWaterfallInput,
): Promise<EmailWaterfallResult> {
  const row: PersonEmailState = {
    ...input,
    pattern_first_at: null,
    pattern_flast: null,
    pattern_first_dot_last: null,
    pattern_firstl: null,
    pattern_firstlast: null,
  };
  row.pattern_first_at = await runPatternFirstAt(ctx, row);
  if (!patternGuessReady(row)) return emailResultFromPersonEmailState(row);
  row.pattern_flast = await runPatternFlast(ctx, row);
  if (!patternGuessReady(row)) return emailResultFromPersonEmailState(row);
  row.pattern_first_dot_last = await runPatternFirstDotLast(ctx, row);
  if (!patternGuessReady(row)) return emailResultFromPersonEmailState(row);
  row.pattern_firstl = await runPatternFirstl(ctx, row);
  if (!patternGuessReady(row) || !providerReady(row))
    return emailResultFromPersonEmailState(row);
  row.pattern_firstlast = await runPatternFirstlast(ctx, row);
  return emailResultFromPersonEmailState(row);
}

/**
 * Onboarding starters need a verified work email in seconds, for many people
 * at once. QuickEnrich answers in about a second with no practical rate limit,
 * and one MillionVerifier check (80 a second, a fifth of ZeroBounce's price)
 * verifies its hit. Kitt's finder, whose hits arrive verified but which admits
 * four lookups a second across every workspace, only runs for a QuickEnrich
 * miss. Neither pays per-pattern validation. Starter phases propagate tool
 * failures instead of recording a miss.
 */
export async function runStarterFastEmail(
  ctx: DeeplinePlayRuntimeContext,
  input: PersonEmailWaterfallInput,
): Promise<EmailWaterfallResult> {
  const row: PersonEmailState = {
    ...input,
    quickenrich_email: null,
    trykitt_email: null,
  };
  if (!providerReady(row)) return emailResultFromPersonEmailState(row);
  row.quickenrich_email = await runQuickEnrichEmail(
    ctx,
    row,
    'millionverifier',
  );
  if (emailFromPersonEmailState(row) !== null)
    return emailResultFromPersonEmailState(row);
  row.trykitt_email = await runKittEmail(ctx, row, 'kitt');
  return emailResultFromPersonEmailState(row);
}

/**
 * Continue completed patterns without repeating their validation calls.
 * Calls remain explicit for the authoring graph; failures intentionally escape.
 */
export async function continuePersonToEmailWaterfall(
  ctx: DeeplinePlayRuntimeContext,
  input: PersonEmailWaterfallInput,
  patternAttempts: Record<string, unknown>,
): Promise<EmailWaterfallResult> {
  const row: PersonEmailState = {
    ...input,
    pattern_first_at: patternAttempts.pattern_first_at,
    pattern_flast: patternAttempts.pattern_flast,
    pattern_first_dot_last: patternAttempts.pattern_first_dot_last,
    pattern_firstl: patternAttempts.pattern_firstl,
    pattern_firstlast: patternAttempts.pattern_firstlast,
    hunter_email: null,
    leadmagic_email: null,
    datagma_email: null,
    findymail_email: null,
    icypeas_email: null,
    prospeo_verified_email: null,
    pdl_email: null,
  };
  if (emailFromPersonEmailState(row) !== null || !providerReady(row))
    return emailResultFromPersonEmailState(row);
  if (hunterReady(row)) row.hunter_email = await runHunterEmail(ctx, row);
  if (emailFromPersonEmailState(row) !== null)
    return emailResultFromPersonEmailState(row);
  row.leadmagic_email = await runLeadmagicEmail(ctx, row);
  if (emailFromPersonEmailState(row) !== null)
    return emailResultFromPersonEmailState(row);
  row.datagma_email = await runDatagmaEmail(ctx, row);
  if (emailFromPersonEmailState(row) !== null)
    return emailResultFromPersonEmailState(row);
  row.findymail_email = await runFindymailEmail(ctx, row);
  if (emailFromPersonEmailState(row) !== null)
    return emailResultFromPersonEmailState(row);
  row.icypeas_email = await runIcypeasEmail(ctx, row);
  if (emailFromPersonEmailState(row) !== null)
    return emailResultFromPersonEmailState(row);
  row.prospeo_verified_email = await runProspeoVerifiedEmail(ctx, row);
  if (emailFromPersonEmailState(row) !== null)
    return emailResultFromPersonEmailState(row);
  row.pdl_email = await runPdlEmail(ctx, row);
  return emailResultFromPersonEmailState(row);
}

/** @deprecated Use runPersonToEmailWaterfall. */
export const runPersonToEmailWaterfallImperatively = runPersonToEmailWaterfall;

/** No leg has answered the row yet (validated or, under `none`, accepted). */
function noEmailYet(row: PersonEmailState): boolean {
  return emailResultFromPersonEmailState(row).email === null;
}

/**
 * QuickEnrich first, then Kitt for what it misses. Kitt first (for workspaces
 * without QuickEnrich included) was tried from 2026-11-03 and reverted: on the
 * Treg answer key it matched 219 of 245 keyed rows against 228 with QuickEnrich
 * first, at the same found rate (decision record 0001).
 */
function includedPersonToEmailSteps<T extends PersonEmailWaterfallInput>(
  validation: EmailValidationMode,
) {
  return steps<T>()
    .step(
      'quickenrich_email',
      async (row, ctx) => {
        try {
          return await runQuickEnrichEmail(ctx, row, validation);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      {
        staleAfterSeconds: 0,
        runIf: (row) => providerReady(row),
      },
    )
    .step(
      'trykitt_email',
      async (row, ctx) => {
        try {
          return await runKittEmail(ctx, row, validation, true);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      {
        staleAfterSeconds: 0,
        runIf: (row) => providerReady(row) && noEmailYet(row),
      },
    )
    .return((row) =>
      // A skipped leg never replaces an actual attempt with null.
      nextEmailFromPersonEmailState(
        Object.fromEntries(
          Object.entries(row).filter(([, value]) => value !== null),
        ),
      ),
    );
}

/**
 * Kitt looks after BounceBan rejected QuickEnrich's catch-all answer: Kitt runs
 * in the included stage only when QuickEnrich found nothing.
 */
type CatchAllRetry = { rejected: string; finder: 'trykitt' };

/**
 * A retried finder's answer: BounceBan's rejection stands whatever the finder
 * says, and a new catch-all answer is settled here, so a rejection still
 * reaches Hunter.
 */
async function settleRetriedEmail(
  ctx: EmailWaterfallStepContext,
  found: unknown,
  rejected: string,
  staleAfterSeconds: number,
): Promise<unknown> {
  const candidate = stepEmail(found) ?? unvalidatedStepEmail(found) ?? '';
  if (candidate.toLowerCase() === rejected.toLowerCase()) {
    return emailValidationRejected(candidate, 'invalid');
  }
  if (!isCatchAllAcceptance(found)) return found;
  const { validation_status: status } = await confirmCatchAllEmail(
    ctx,
    candidate,
    staleAfterSeconds,
  );
  if (status === 'valid') {
    return isAcceptedAlternateEmail(found)
      ? { ...found, validation_status: undefined }
      : candidate;
  }
  return status === 'invalid'
    ? emailValidationRejected(candidate, 'invalid')
    : found;
}

/**
 * Second stage of the default waterfall: Findymail, then Hunter, after a
 * retry of the included finder that has not looked when BounceBan rejected the
 * other's catch-all answer. The finders and pattern guesses the default no
 * longer runs are left out of this program entirely, not pinned off: every
 * leg's code is part of the stored static graph, and plays that embed this one
 * have a fixed revision storage budget.
 * Explicit callers of `personToEmailSteps` keep the legacy order.
 *
 * Findymail leads because Kitt's finder found none of 19 known-real people on
 * Microsoft-hosted domains in a 2026-11-02 test, where Findymail got 15 right
 * and Hunter 11. Authors who own their waterfall can use LeadMagic
 * (`runLeadmagicEmail`) instead; it got 10 of those 19 and averages ~9.5 s
 * per lookup.
 */
function fallbackPersonToEmailSteps<T extends PersonEmailWaterfallInput>(
  validation: EmailValidationMode,
  catchAllRetry: (row: T) => CatchAllRetry | null,
  confirmCatchAll: boolean,
  staleAfterSeconds: number,
) {
  return (
    steps<T>()
      // Kitt, when BounceBan rejected QuickEnrich's catch-all answer. Its own
      // catch-all answer is settled in its leg, so a rejection still reaches
      // Findymail and Hunter.
      .step(
        'trykitt_email',
        async (row, ctx) => {
          try {
            return await settleRetriedEmail(
              ctx,
              await runKittEmail(ctx, row, validation, true),
              catchAllRetry(row)?.rejected ?? '',
              staleAfterSeconds,
            );
          } catch (error) {
            return failedEmailLeg(error);
          }
        },
        {
          staleAfterSeconds: 0,
          runIf: (row) => catchAllRetry(row)?.finder === 'trykitt',
        },
      )
      .step(
        'findymail_email',
        async (row, ctx) => {
          try {
            return await runFindymailEmailWithValidation(
              ctx,
              row,
              validation,
              true,
            );
          } catch (error) {
            return failedEmailLeg(error);
          }
        },
        {
          staleAfterSeconds: 0,
          runIf: (row) => providerReady(row) && noEmailYet(row),
        },
      )
      // A Findymail catch-all is settled here, not after the stage, so that a
      // BounceBan rejection still lets Hunter try.
      .step(
        'findymail_catch_all_confirmation',
        (row, ctx) =>
          confirmCatchAllEmail(
            ctx,
            stepEmail(row.findymail_email),
            staleAfterSeconds,
          ),
        {
          staleAfterSeconds: 0,
          runIf: (row) =>
            confirmCatchAll && isCatchAllAcceptance(row.findymail_email),
        },
      )
      .step(
        'hunter_email',
        async (row, ctx) => {
          try {
            return await runHunterEmailWithValidation(
              ctx,
              row,
              validation,
              true,
            );
          } catch (error) {
            return failedEmailLeg(error);
          }
        },
        {
          staleAfterSeconds: 0,
          runIf: (row) =>
            hunterReady(row) &&
            (noEmailYet(row) ||
              row.findymail_catch_all_confirmation?.validation_status ===
                'invalid'),
        },
      )
      .return((row) => {
        const confirmation = row.findymail_catch_all_confirmation;
        const findymailEmail = stepEmail(row.findymail_email);
        const state =
          confirmation?.validation_status === 'invalid' && findymailEmail
            ? {
                ...row,
                findymail_email: emailValidationRejected(
                  findymailEmail,
                  'invalid',
                ),
              }
            : row;
        const result = emailResultFromPersonEmailState(state);
        return confirmation && result.source === 'findymail_email'
          ? withCatchAllConfirmation(
              result,
              confirmation,
              'fallback_catch_all_confirmation',
            )
          : result;
      })
  );
}

/**
 * Kitt stops at catch-all on a domain that accepts every address, but BounceBan
 * can see further: in a 2026-11-02 test on such domains, real addresses came
 * back deliverable at score 97 and invented ones undeliverable at score 0.
 */
async function confirmCatchAllEmail(
  ctx: EmailWaterfallStepContext,
  email: string | null,
  staleAfterSeconds = 0,
): Promise<Record<string, unknown>> {
  try {
    const execution = await ctx.tools.execute({
      ...emailReadOptions(staleAfterSeconds),
      id: 'catch_all_confirmation',
      tool: 'bounceban_verify_single',
      retry: {
        maximumAttempts: 3,
        initialIntervalMs: 1_000,
        maximumIntervalMs: 4_000,
      },
      description: 'Confirm an email on a catch-all domain.',
      input: { email: email ?? '' },
    });
    return { email, validation_status: validationStatus(execution) };
  } catch (error) {
    return { ...failedEmailLeg(error), email };
  }
}

export async function verifyProviderAgreementEmail(
  ctx: EmailWaterfallStepContext,
  candidate: string,
  validation: Exclude<EmailValidationMode, 'none'>,
  confirmCatchAll: boolean,
  staleAfterSeconds: number,
) {
  const evidence = { accepted: true, source: 'provider_domain_agreement' };
  const checked =
    validation === 'zerobounce'
      ? validatedEmail(
          await ctx.tools
            .execute({
              ...emailReadOptions(staleAfterSeconds),
              id: 'provider_domain_agreement_zerobounce',
              tool: 'zerobounce_validate',
              description:
                'Verify a mailbox at a domain reported by two finders.',
              input: { email: candidate },
            })
            .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds)),
          candidate,
          {},
          evidence,
        )
      : await kittVerdictWithRecheck(
          ctx,
          await ctx.tools
            .execute({
              ...emailReadOptions(staleAfterSeconds),
              id: 'provider_domain_agreement_validation',
              tool: 'trykitt_verify_email',
              description:
                'Verify a mailbox at a domain reported by two finders.',
              input: { email: candidate, realtime: true },
            })
            .catch(millionVerifierFailover(ctx, candidate, staleAfterSeconds)),
          candidate,
          { staleAfterSeconds },
          evidence,
        );
  if (isCatchAllAcceptance(checked)) {
    const verification = confirmCatchAll
      ? await confirmCatchAllEmail(ctx, candidate, staleAfterSeconds)
      : checked;
    return {
      verified:
        typeof verification === 'object' &&
        verification.validation_status === 'valid',
      verification,
    };
  }
  return {
    verified: stepEmail(checked)?.toLowerCase() === candidate.toLowerCase(),
    verification: checked,
  };
}

/**
 * Deliverable makes the email valid. Undeliverable drops it, so the waterfall
 * can look further. Anything else, an outage included, leaves it catch-all.
 */
function withCatchAllConfirmation(
  result: EmailWaterfallResult,
  confirmation: Record<string, unknown> | null | undefined,
  attempt: `${string}_catch_all_confirmation`,
): EmailWaterfallResult {
  if (!confirmation) return result;
  const attempts = { ...result.attempts, [attempt]: confirmation };
  const confirmed = {
    ...result,
    attempts,
    waterfall_attempts: attempts,
  };
  if (confirmation.validation_status === 'valid') {
    return { ...confirmed, validation_status: 'valid' };
  }
  if (confirmation.validation_status === 'invalid') {
    return {
      ...confirmed,
      email: null,
      source: null,
      validated: false,
      validation_status: null,
    };
  }
  return confirmed;
}

/**
 * The default name + domain waterfall: free MX check, QuickEnrich then Kitt,
 * then Findymail and Hunter. BounceBan checks catch-all answers by default.
 * MillionVerifier rechecks a Kitt `unknown` verdict and a Kitt rejection that
 * came from its identity check alone.
 * `validation` picks how QuickEnrich and Hunter hits are checked (default
 * `kitt`). Explicit legacy step programs (`personToEmailSteps`) keep
 * their order.
 */
export function includedFirstPersonToEmailSteps<
  T extends PersonEmailWaterfallInput,
>(
  options: {
    validation?: EmailValidationMode;
    /**
     * Check catch-all answers with BounceBan unless `validation` is `none`.
     */
    confirmCatchAll?: boolean;
    staleAfterSeconds?: number;
  } = {},
) {
  const validation = emailValidationMode(options.validation);
  const confirmCatchAll = options.confirmCatchAll ?? validation !== 'none';
  const staleAfterSeconds = options.staleAfterSeconds ?? 0;
  return steps<T>()
    .step(
      'mail_domain',
      async (row, ctx) => {
        try {
          return await resolveMailDomain(ctx, row);
        } catch (error) {
          return failedEmailLeg(error);
        }
      },
      { staleAfterSeconds: 0 },
    )
    .step('included_email', includedPersonToEmailSteps<T>(validation), {
      staleAfterSeconds: 0,
    })
    .step(
      'included_catch_all_confirmation',
      (row, ctx) =>
        confirmCatchAllEmail(ctx, row.included_email.email, staleAfterSeconds),
      {
        staleAfterSeconds: 0,
        runIf: (row) =>
          confirmCatchAll &&
          row.included_email.validation_status === 'catch_all',
      },
    )
    .step(
      'fallback_email',
      (row, ctx) =>
        ctx.runSteps(
          fallbackPersonToEmailSteps<typeof row>(
            validation,
            (input) => {
              const { email, source, attempts } = input.included_email;
              if (
                !email ||
                input.included_catch_all_confirmation?.validation_status !==
                  'invalid' ||
                !providerReady(input)
              ) {
                return null;
              }
              if (source === 'quickenrich_email' && !attempts.trykitt_email) {
                return { rejected: email, finder: 'trykitt' };
              }
              return null;
            },
            confirmCatchAll,
            staleAfterSeconds,
          ),
          row,
        ),
      {
        staleAfterSeconds: 0,
        runIf: (row) =>
          row.included_email.email === null ||
          row.included_catch_all_confirmation?.validation_status === 'invalid',
      },
    )
    .step(
      'fallback_catch_all_confirmation',
      (row, ctx) =>
        confirmCatchAllEmail(
          ctx,
          row.fallback_email?.email ?? null,
          staleAfterSeconds,
        ),
      {
        staleAfterSeconds: 0,
        // Findymail and a retried finder settle their own catch-all answers.
        runIf: (row) =>
          confirmCatchAll &&
          row.fallback_email?.source === 'hunter_email' &&
          row.fallback_email.validation_status === 'catch_all',
      },
    )
    .return((row) => {
      const included = withCatchAllConfirmation(
        row.included_email,
        row.included_catch_all_confirmation,
        'included_catch_all_confirmation',
      );
      const result =
        included.email !== null
          ? included
          : row.fallback_email
            ? withCatchAllConfirmation(
                row.fallback_email,
                row.fallback_catch_all_confirmation,
                'fallback_catch_all_confirmation',
              )
            : null;
      if (!result) throw new Error('Email waterfall has no terminal result.');
      const attempts = { ...result.attempts, ...included.attempts };
      return {
        ...result,
        validated: result.validated && result.validation_status !== 'catch_all',
        attempts,
        waterfall_attempts: attempts,
      };
    });
}

export async function runPreferredEmail(
  ctx: DeeplinePlayRuntimeContext,
  input: PersonEmailWaterfallInput & {
    validation?: EmailValidationMode;
    confirm_catch_all?: boolean;
  },
): Promise<EmailWaterfallResult> {
  const validation = emailValidationMode(input.validation);
  const confirmCatchAll = input.confirm_catch_all ?? validation !== 'none';
  const domain = normalizeDomain(input.domain);
  const policy = {
    domain,
    strict_domain: 'prefer' as const,
    alternate_domains: input.alternate_domains,
  };
  const row: PersonEmailState = {
    ...policy,
    first_name: input.first_name,
    last_name: input.last_name,
    company_name: input.company_name,
    linkedin_url: input.linkedin_url,
    staleAfterSeconds: input.staleAfterSeconds,
  };
  try {
    row.mail_domain = await resolveMailDomain(ctx, row);
  } catch (error) {
    row.mail_domain = failedEmailLeg(error);
  }
  const attempts: Record<string, unknown> = { mail_domain: row.mail_domain };
  let alternate: EmailWaterfallResult | undefined;
  let savedAlternate: unknown;
  const confirmations = new Map<string, Record<string, unknown>>();
  const finders = [
    ['quickenrich_email', () => runQuickEnrichEmail(ctx, row, validation)],
    [
      'trykitt_email',
      () => runKittEmail(ctx, row, validation, true, savedAlternate),
    ],
    [
      'findymail_email',
      () =>
        runFindymailEmailWithValidation(
          ctx,
          row,
          validation,
          true,
          savedAlternate,
        ),
    ],
    [
      'hunter_email',
      () =>
        runHunterEmailWithValidation(
          ctx,
          row,
          validation,
          true,
          savedAlternate,
        ),
    ],
  ] as const;
  const done = (answer: EmailWaterfallResult) => ({
    ...answer,
    validated: answer.validated && answer.validation_status !== 'catch_all',
    attempts,
    waterfall_attempts: attempts,
  });
  for (const [source, find] of finders) {
    if (!(source === 'hunter_email' ? hunterReady(row) : providerReady(row)))
      continue;
    try {
      row[source] = await find();
    } catch (error) {
      row[source] = failedEmailLeg(error);
    }
    attempts[source] = row[source];
    let candidate = nextEmailFromPersonEmailState({
      ...policy,
      mail_domain: row.mail_domain,
      [source]: row[source],
    });
    if (!candidate.email) continue;
    if (confirmCatchAll && candidate.validation_status === 'catch_all') {
      const attempt = `${source}_catch_all_confirmation` as const;
      const mailbox = candidate.email.toLowerCase();
      const confirmation =
        confirmations.get(mailbox) ??
        (await confirmCatchAllEmail(
          ctx,
          candidate.email,
          input.staleAfterSeconds,
        ));
      confirmations.set(mailbox, confirmation);
      attempts[attempt] = confirmation;
      if (confirmation.validation_status === 'invalid') {
        row[source] = emailValidationRejected(candidate.email, 'invalid');
        continue;
      }
      candidate = withCatchAllConfirmation(candidate, confirmation, attempt);
    }
    if (candidate.email && emailDomain(candidate.email) === domain)
      return done(candidate);
    if (!alternate) {
      alternate = candidate;
      savedAlternate = row[source];
    }
  }
  return done(
    alternate ??
      nextEmailFromPersonEmailState({ mail_domain: row.mail_domain }),
  );
}

/**
 * Resolve one work email from first name, last name, and domain.
 * Waterfall: mail-domain MX check → QuickEnrich → Kitt → Findymail → Hunter,
 * with finder hits checked by the selected `validation`. BounceBan checks
 * catch-all answers by default when mailbox validation is enabled.
 */
export async function nameAndDomainToEmailWaterfallHandler(
  ctx: DeeplinePlayRuntimeContext,
  input: PersonEmailWaterfallInput & {
    validation?: EmailValidationMode;
    confirm_catch_all?: boolean;
  },
): Promise<{
  email: string | null;
  email_source: string | null;
  email_validated: boolean;
  email_validation_status: EmailValidationStatus | null;
  email_attempts: Record<string, unknown>;
  waterfall_attempts: Record<string, unknown>;
}> {
  const result = await ctx.runSteps(
    includedFirstPersonToEmailSteps<typeof input>({
      validation: emailValidationMode(input.validation),
      confirmCatchAll: input.confirm_catch_all,
      staleAfterSeconds: input.staleAfterSeconds,
    }),
    input,
    { staleAfterSeconds: 0 },
  );
  return nameAndDomainEmailOutput(result);
}

export function nameAndDomainEmailOutput(result: EmailWaterfallResult) {
  return {
    email: result.email,
    email_source: result.source,
    email_validated: result.validated,
    email_validation_status: result.validation_status ?? null,
    email_attempts: result.attempts,
    waterfall_attempts: result.waterfall_attempts,
  };
}
