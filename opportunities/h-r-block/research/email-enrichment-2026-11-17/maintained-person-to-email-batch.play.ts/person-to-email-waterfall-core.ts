/**
 * The person-to-email resolver shared by `person-to-email-waterfall.play.ts`
 * (one person) and `person-to-email-waterfall-batch.play.ts` (a CSV).
 */
import {
  isProviderUnavailable,
  type DeeplinePlayRuntimeContext,
} from 'deepline';
import {
  emailDomain,
  emailValidationMode,
  mxFor,
  nameAndDomainEmailOutput,
  normalizeAlternateEmailDomains,
  normalizedCompanyDomain,
  runPreferredEmail,
  verifyProviderAgreementEmail,
  type EmailDomainCheckMode,
  type EmailValidationMode,
} from './name-and-domain-to-email-waterfall-core';
import { earlierCandidates } from './person-email-finder-evidence';
import { isEmployerDomain, nameMatch } from './find-professional-core';
import {
  errorWaterfallAttempt,
  isProviderAttemptError,
  unavailableWaterfallAttempt,
} from './waterfall-attempts';

export type PersonEmailOptions = {
  linkedin_lookup?: boolean;
  strict_domain?: boolean | EmailDomainCheckMode;
  confirm_catch_all?: boolean;
  alternate_domains?: string[];
  provider_domain_agreement?: boolean;
  validation?: EmailValidationMode;
  staleAfterSeconds?: number;
};

export type PersonEmailInput = Record<string, unknown> & {
  linkedin_url?: string;
  first_name?: string;
  last_name?: string;
  domain?: string;
  company_name?: string;
};

export type PersonEmailRoute = 'linkedin' | 'name_and_domain';

export type PersonEmailResult = {
  email: string | null;
  email_source: string | null;
  email_route: PersonEmailRoute | null;
  email_validated: boolean;
  email_validation_status: string | null;
  miss_reason: string | null;
  waterfall_attempts: Partial<
    Record<
      PersonEmailRoute | 'linkedin_lookup' | 'provider_domain_agreement',
      unknown
    >
  >;
};

export const DEFAULT_COLUMNS = {
  linkedin_url: 'LINKEDIN_URL',
  first_name: 'FIRST_NAME',
  last_name: 'LAST_NAME',
  domain: 'COMPANY_DOMAIN',
  company_name: 'COMPANY_NAME',
  alternate_domains: 'ALTERNATE_DOMAINS',
} as const satisfies Record<string, string>;

function text(value: unknown): string {
  return typeof value === 'string' ? value.trim() : '';
}

function record(value: unknown): Record<string, unknown> {
  return value !== null && typeof value === 'object' && !Array.isArray(value)
    ? (value as Record<string, unknown>)
    : {};
}

/** A child play's output, whether returned bare or under `output`. */
function childOutput(value: unknown): Record<string, unknown> {
  const result = record(value);
  return 'output' in result ? record(result.output) : result;
}

export function personEmailFreshness(value = 2_592_000): number {
  if (!Number.isSafeInteger(value) || value < 0)
    throw new Error('staleAfterSeconds must be a non-negative whole number.');
  return value;
}

export async function resolvePersonEmail(
  ctx: DeeplinePlayRuntimeContext,
  input: PersonEmailInput & PersonEmailOptions,
  options: PersonEmailOptions = input,
): Promise<PersonEmailResult> {
  const staleAfterSeconds = personEmailFreshness(options.staleAfterSeconds);
  let linkedin_url = text(input.linkedin_url);
  const first_name = text(input.first_name);
  const last_name = text(input.last_name);
  const suppliedDomain = text(input.domain);
  const domain = normalizedCompanyDomain(suppliedDomain);
  const company_name = text(input.company_name);
  const hasNameAndDomain = Boolean(first_name && last_name && domain);
  const domainMode =
    options.strict_domain === true
      ? 'strict'
      : options.strict_domain === false
        ? 'any'
        : (options.strict_domain ?? 'prefer');
  const preferInputDomain = domainMode === 'prefer' && !!domain;
  const strict_domain = domainMode === 'strict';
  const validation = emailValidationMode(options.validation);
  const alternate_domains = normalizeAlternateEmailDomains(
    options.alternate_domains,
  );
  const domainOptions = strict_domain
    ? { strict_domain: true }
    : preferInputDomain
      ? { strict_domain: 'prefer' as const }
      : domainMode === 'any' && domain && alternate_domains === undefined
        ? { strict_domain: 'any' as const }
        : {};
  const waterfall_attempts: PersonEmailResult['waterfall_attempts'] = {};

  const result = (
    route: PersonEmailRoute | null,
    child: Record<string, unknown>,
    miss_reason: string | null,
  ): PersonEmailResult => ({
    email: route ? text(child.email) : null,
    email_source: route ? text(child.email_source) || null : null,
    email_route: route,
    email_validated: route ? child.email_validated === true : false,
    email_validation_status: route
      ? text(child.email_validation_status) ||
        (validation === 'none' && child.email_validated !== true
          ? 'unvalidated'
          : null)
      : null,
    miss_reason,
    waterfall_attempts,
  });
  if (
    suppliedDomain &&
    !domain &&
    (!linkedin_url || strict_domain || alternate_domains !== undefined)
  )
    return result(null, {}, 'invalid_company_domain');
  if ((strict_domain || alternate_domains !== undefined) && !domain)
    return result(null, {}, 'missing_company_domain');
  if (!linkedin_url && !hasNameAndDomain)
    return result(null, {}, 'missing_identifiers');

  const finish = async (answer: PersonEmailResult) => {
    if (
      answer.email ||
      options.provider_domain_agreement !== true ||
      validation === 'none' ||
      (domainMode !== 'auto' && domainMode !== 'prefer') ||
      alternate_domains !== undefined ||
      !hasNameAndDomain ||
      !domain
    )
      return answer;

    const { mismatches, previouslyChecked } =
      earlierCandidates(waterfall_attempts);
    const attempts: Array<Record<string, unknown>> = [];
    for (const [returnedDomain, { finders, candidates }] of mismatches) {
      if (
        finders.size < 2 ||
        returnedDomain === domain ||
        !isEmployerDomain(returnedDomain)
      )
        continue;
      const evidence = { domain: returnedDomain, finders: [...finders] };
      for (const [email, { route, field }] of candidates) {
        if (
          previouslyChecked.has(email) ||
          nameMatch(email, first_name, last_name) !== 'surname'
        )
          continue;
        const mx = await mxFor(ctx, returnedDomain);
        if (mx.has_mx !== true) {
          attempts.push({ ...evidence, outcome: 'mx_not_confirmed' });
          break;
        }
        const { verified, verification } = await verifyProviderAgreementEmail(
          ctx,
          email,
          validation,
          options.confirm_catch_all !== false,
          staleAfterSeconds,
        ).catch((error: unknown) => {
          if (isProviderUnavailable(error))
            return {
              verified: false,
              verification: unavailableWaterfallAttempt(error),
            };
          if (!isProviderAttemptError(error)) throw error;
          return {
            verified: false,
            verification: errorWaterfallAttempt(error),
          };
        });
        attempts.push({ ...evidence, email, verified, verification });
        if (verified) {
          waterfall_attempts.provider_domain_agreement = attempts;
          return result(
            route,
            {
              email,
              email_source: field,
              email_validated: true,
              email_validation_status: 'valid',
            },
            null,
          );
        }
      }
    }
    if (attempts.length)
      waterfall_attempts.provider_domain_agreement = attempts;
    return answer;
  };

  const findEmail = async (): Promise<PersonEmailResult> => {
    // Name and domain first: it is the cheaper, measured route, and it passes
    // the profile URL along to the finders that use it. The LinkedIn route then
    // covers rows it could not solve, including rows with only a profile URL.
    let savedAlternate: PersonEmailResult | undefined;
    if (first_name && last_name && domain) {
      const finderInput = {
        first_name,
        last_name,
        domain,
        staleAfterSeconds,
        ...domainOptions,
        ...(alternate_domains === undefined ? {} : { alternate_domains }),
        ...(company_name ? { company_name } : {}),
        ...(linkedin_url ? { linkedin_url } : {}),
        ...(options.validation === undefined ? {} : { validation }),
        ...(options.confirm_catch_all === undefined || validation === 'none'
          ? {}
          : { confirm_catch_all: options.confirm_catch_all }),
      };
      const nameDomain = preferInputDomain
        ? await ctx.step(
            'name_and_domain_preferred_email',
            async () =>
              nameAndDomainEmailOutput(
                await runPreferredEmail(ctx, finderInput),
              ),
            { staleAfterSeconds: 0 },
          )
        : childOutput(
            await ctx.runPlay(
              'name_and_domain_email',
              'prebuilt/name-and-domain-to-email-waterfall',
              finderInput,
              {
                description: 'Find a work email from name and company domain.',
              },
            ),
          );
      waterfall_attempts.name_and_domain = nameDomain.waterfall_attempts ?? {};
      const email = text(nameDomain.email);
      if (email) {
        const answer = result('name_and_domain', nameDomain, null);
        if (!preferInputDomain || emailDomain(email) === domain) return answer;
        savedAlternate = answer;
      }
    }

    if (!linkedin_url && hasNameAndDomain && options.linkedin_lookup === true) {
      try {
        const profile = childOutput(
          await ctx.runPlay(
            'find_linkedin_profile',
            'prebuilt/person-to-linkedin',
            {
              first_name,
              last_name,
              domain,
              require_company_match: true,
              staleAfterSeconds,
              ...(company_name ? { company_name } : {}),
            },
            {
              description:
                'Find the contact’s LinkedIn profile by name and company.',
            },
          ),
        );
        waterfall_attempts.linkedin_lookup = profile.waterfall_attempts ?? {};
        linkedin_url = text(profile.linkedin_url);
      } catch (error) {
        if (!savedAlternate) throw error;
        if (isProviderUnavailable(error)) {
          waterfall_attempts.linkedin_lookup =
            unavailableWaterfallAttempt(error);
        } else if (isProviderAttemptError(error)) {
          waterfall_attempts.linkedin_lookup = errorWaterfallAttempt(error);
        } else {
          throw error;
        }
      }
    }

    if (!linkedin_url)
      return savedAlternate ?? result(null, {}, 'no_valid_work_email');

    const rejected = savedAlternate
      ? [...earlierCandidates(waterfall_attempts).rejected]
      : [];
    const linkedin = childOutput(
      await ctx.runPlay(
        'linkedin_email',
        'prebuilt/person-linkedin-to-email',
        {
          linkedin_url,
          staleAfterSeconds,
          // Lets Prospeo match a member-id profile URL (`/in/ACwAA…`).
          ...(hasNameAndDomain ? { first_name, last_name } : {}),
          ...(domain ? { domain } : {}),
          ...domainOptions,
          ...(rejected.length ? { rejected_emails: rejected } : {}),
          ...(domain && domainMode === 'auto'
            ? { strict_domain: domainMode }
            : {}),
          ...(alternate_domains === undefined ? {} : { alternate_domains }),
          ...(options.validation === undefined ? {} : { validation }),
        },
        {
          description: hasNameAndDomain
            ? 'Look for a work email from the LinkedIn profile after name and domain.'
            : 'Find a work email from the LinkedIn profile.',
        },
      ),
    );
    waterfall_attempts.linkedin = linkedin.waterfall_attempts ?? {};
    const email = text(linkedin.email);
    if (
      email &&
      !rejected.includes(email.toLowerCase()) &&
      (!savedAlternate ||
        (emailDomain(email) === domain &&
          (!savedAlternate.email_validated ||
            linkedin.email_validation_status !== 'catch_all')))
    ) {
      return result('linkedin', linkedin, null);
    }
    return savedAlternate ?? result(null, {}, 'no_valid_work_email');
  };
  return finish(await findEmail());
}

export function emailResultField<Field extends keyof PersonEmailResult>(
  row: Record<string, unknown>,
  field: Field,
): PersonEmailResult[Field] | null {
  const value = record(row.email_result)[field];
  return (value ?? null) as PersonEmailResult[Field] | null;
}
