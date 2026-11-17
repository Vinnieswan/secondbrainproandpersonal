type Attempt = Record<string, unknown>;

const PROVIDER_BY_FIELD: Record<string, string> = {
  quickenrich_email: 'quickenrich',
  trykitt_email: 'trykitt',
  findymail_email: 'findymail',
  findymail_business_profile_email: 'findymail',
  hunter_email: 'hunter',
  prospeo_verified_email: 'prospeo',
};

function record(value: unknown): Attempt {
  return value && typeof value === 'object' && !Array.isArray(value)
    ? (value as Attempt)
    : {};
}

export function earlierCandidates(attempts: unknown) {
  const providers = new Map<string, Set<string>>();
  const rejected = new Set<string>();
  const previouslyChecked = new Set<string>();
  const mismatches = new Map<
    string,
    {
      finders: Set<string>;
      candidates: Map<
        string,
        { route: 'name_and_domain' | 'linkedin'; field: string }
      >;
    }
  >();
  for (const route of ['name_and_domain', 'linkedin'] as const) {
    for (const [field, value] of Object.entries(
      record(record(attempts)[route]),
    )) {
      const attempt = record(value);
      const raw = attempt.candidate_email ?? attempt.email ?? value;
      if (typeof raw !== 'string') continue;
      const email = raw.toLowerCase();
      if (
        attempt.outcome === 'validation_rejected' ||
        attempt.outcome === 'validation_uncertain' ||
        field.endsWith('_catch_all_confirmation')
      )
        previouslyChecked.add(email);
      if (
        (attempt.outcome === 'validation_rejected' &&
          attempt.rejection_reason !== 'invalid_identity_provider') ||
        (field.endsWith('_catch_all_confirmation') &&
          attempt.validation_status === 'invalid')
      )
        rejected.add(email);
      const provider = PROVIDER_BY_FIELD[field];
      if (!provider || !email.includes('@')) continue;
      const matches = providers.get(email) ?? new Set<string>();
      matches.add(provider);
      providers.set(email, matches);
      if (attempt.outcome === 'domain_mismatch') {
        const domain = email.split('@')[1]!;
        const group = mismatches.get(domain) ?? {
          finders: new Set(),
          candidates: new Map(),
        };
        group.finders.add(provider);
        if (!group.candidates.has(email))
          group.candidates.set(email, { route, field });
        mismatches.set(domain, group);
      }
    }
  }
  return { providers, rejected, mismatches, previouslyChecked };
}
