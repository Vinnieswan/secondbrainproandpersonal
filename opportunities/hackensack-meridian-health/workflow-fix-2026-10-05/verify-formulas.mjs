import fs from 'node:fs';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const dir = path.dirname(fileURLToPath(import.meta.url));
const input = JSON.parse(fs.readFileSync(path.join(dir, 'all-inputs.json')));
const keys = Object.keys(input).filter(k => /^[a-z_]+$/.test(k));
function evaluate(file, values) {
  const expression = fs.readFileSync(path.join(dir, file), 'utf8')
    .replaceAll('@"Extract Physician Order Values".', '');
  return new Function(...keys, `return (${expression});`)(...keys.map(k => values[k]));
}

const cases = [
  ['actual extracted arm', () => {}, true],
  ['normalized alias', d => { d.order_context.arm = ' MONOTHERAPY   DOSE ESCALATION AND SAFETY EXPANSION '; }, true],
  ['legacy alias', d => { d.order_context.arm = 'BG-C0979 monotherapy'; }, true],
  ['combination arm', d => { d.order_context.arm = 'Combination'; }, false],
  ['empty arm', d => { d.order_context.arm = ''; }, false],
  ['different phase', d => { d.order_context.phase = 'Phase 1b'; }, false],
  ['different visit', d => { d.order_context.day = 2; }, false],
  ['different protocol', d => { d.study.protocol_number.value = 'OTHER'; }, false],
  ['unsupported selection', d => { d.order_context.selection_supported = false; }, false],
  ['additional drug', d => { d.drug_administration.push(structuredClone(d.drug_administration[0])); }, false],
];
for (const [name, mutate, expected] of cases) {
  const values = structuredClone(input);
  mutate(values);
  assert.equal(evaluate('profile-after-linked.js', values), expected, name);
  const sections = evaluate('sections-after.js', values);
  assert.equal(sections.reduce((n, s) => n + s.instruction_count, 0), expected ? 18 : 0, name);
  const review = evaluate('review-after.js', values);
  assert.equal(review.includes('SOURCE / VISIT MISMATCH'), !expected, name);
}
console.log('Passed 10 scenarios across profile, section assembly, and review formulas.');
