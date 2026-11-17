/** @mermaid
 * flowchart TD
 * contacts[("Contact rows")] --> emails[("Email rows")]
 * emails --> loop
 * subgraph loop["For each contact"]
 *   waterfall["Resolve work email for one person"]
 * end
 * loop --> out["Return enriched rows"]
 */
import deepline from 'deepline';
import type { ColumnMap, CsvInput } from 'deepline';
import { normalizeAlternateEmailDomains } from './name-and-domain-to-email-waterfall-core';
import {
  DEFAULT_COLUMNS,
  emailResultField,
  personEmailFreshness,
  resolvePersonEmail,
  type PersonEmailInput,
  type PersonEmailOptions,
} from './person-to-email-waterfall-core';

export const config = {
  name: 'person-to-email-batch',
  description:
    'Find work emails for a CSV from names and company domains or LinkedIn profiles. The main domain drives lookups. The waterfall prefers an eligible address on the supplied domain. Set strict_domain to auto to stop at the first eligible address.',
};

function rowAlternateDomains(value: unknown, defaults: string[] | undefined) {
  if (typeof value !== 'string')
    return value === undefined || value === null
      ? defaults
      : normalizeAlternateEmailDomains(value);
  const cell = value.trim();
  if (!cell) return defaults;
  if (cell.startsWith('['))
    return normalizeAlternateEmailDomains(JSON.parse(cell));
  const domains = cell.split(/[\s,;|，；｜、•·]+/u).filter(Boolean);
  if (domains.length === 0)
    throw new Error('ALTERNATE_DOMAINS must contain a domain or [].');
  return normalizeAlternateEmailDomains(domains);
}

export default async function (
  input: PersonEmailOptions & {
    csv: CsvInput<PersonEmailInput>;
    columns?: ColumnMap<PersonEmailInput>;
  },
) {
  const defaults = normalizeAlternateEmailDomains(input.alternate_domains);
  const staleAfterSeconds = personEmailFreshness(input.staleAfterSeconds);
  // @mermaid-node contacts type:"dataset" out:"contacts"
  const contacts = await deepline.csv<PersonEmailInput>(input.csv, {
    description: 'Load contact rows for work-email resolution.',
    columns: { ...DEFAULT_COLUMNS, ...input.columns },
  });
  // @mermaid-node emails type:"dataset" out:"rows"
  const rows = await deepline
    .dataset('person_email_rows', contacts)
    // @mermaid-node waterfall out:"email_result"
    .withColumn('email_result', (row) =>
      resolvePersonEmail(deepline, row, {
        ...input,
        staleAfterSeconds,
        alternate_domains: rowAlternateDomains(row.alternate_domains, defaults),
      }),
    )
    .withColumn('email', (row) => emailResultField(row, 'email'))
    .withColumn('email_source', (row) => emailResultField(row, 'email_source'))
    .withColumn('email_route', (row) => emailResultField(row, 'email_route'))
    .withColumn(
      'email_validated',
      (row) => emailResultField(row, 'email_validated') === true,
    )
    .withColumn('email_validation_status', (row) =>
      emailResultField(row, 'email_validation_status'),
    )
    .withColumn('miss_reason', (row) => emailResultField(row, 'miss_reason'))
    .withColumn(
      'waterfall_attempts',
      (row) => emailResultField(row, 'waterfall_attempts') ?? {},
    )
    .run({
      description:
        'Resolve a work email for each contact, trying name and company domain first.',
    });

  // @mermaid-node out out:"$output"
  return { rows };
}
