"""Read-only checks of the preserved WPP baseline; diagnostics, not an accuracy score."""
import json
from pathlib import Path
from decimal import Decimal
from collections import Counter
from datetime import date

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
inventory = json.loads((HERE / 'inventory.json').read_text())
pipeline = json.loads((HERE / 'pipeline-snapshot.json').read_text())
schema = pipeline['processors'][1]['config']['instructions']['schema']
issues, records, evidence = [], [], []

def validate(obj, fields, where):
    for f in fields:
        name, kind = f['name'], f['type']
        loc = f'{where}.{name}'
        if name not in obj:
            issues.append({'path': loc, 'issue': 'missing key', 'required': f['required']})
            continue
        v = obj[name]
        if v is None:
            continue
        good = {'text': isinstance(v, str), 'date': isinstance(v, str),
                'number': isinstance(v, (int, float)) and not isinstance(v, bool),
                'boolean': isinstance(v, bool), 'enum': v in f.get('enum', []),
                'array': isinstance(v, list)}[kind]
        if not good:
            issues.append({'path': loc, 'issue': 'type/enum mismatch', 'value': v})
        if kind == 'date':
            try:
                date.fromisoformat(v)
            except (ValueError, TypeError):
                issues.append({'path': loc, 'issue': 'invalid ISO date', 'value': v})
        if kind == 'array' and good:
            for i, item in enumerate(v):
                validate(item, f['subfields'], f'{loc}[{i}]')

def dec(v):
    return Decimal(str(v))

def flatten_citations(v, path=''):
    if isinstance(v, dict):
        if 'value' in v and 'citations' in v:
            yield path, v
        else:
            for k, x in v.items():
                yield from flatten_citations(x, f'{path}.{k}')
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from flatten_citations(x, f'{path}[{i}]')

def unwrap(v):
    if isinstance(v, dict):
        if 'value' in v and 'citations' in v:
            return v['value']
        return {k: unwrap(x) for k, x in v.items()}
    if isinstance(v, list):
        return [unwrap(x) for x in v]
    return v

citation_stats = Counter()
for d in inventory:
    x = json.loads((ROOT / d['result']).read_text())['result']
    validate(x, schema, d['id'])
    c = json.loads((ROOT / 'wpp_idp_extract_results/with_citations' / Path(d['result']).name).read_text())['result']
    if unwrap(c) != x:
        issues.append({'path': d['id'], 'issue': 'clean vs cited values differ'})
    p = json.loads((HERE / 'parse-results' / Path(d['result']).name).read_text())['parse_response']
    if p['usage']['num_pages'] != d['pages']:
        issues.append({'path': d['id'], 'issue': 'parse page count mismatch'})
    for loc, v in flatten_citations(c):
        if v['value'] is not None:
            citation_stats['non_null_fields'] += 1
            citation_stats['non_null_with_citations' if v['citations'] else 'non_null_without_citations'] += 1
        for cit in v['citations']:
            page = (cit.get('bbox') or {}).get('original_page') or (cit.get('bbox') or {}).get('page')
            if page is not None and not 1 <= page <= d['pages']:
                issues.append({'path': d['id']+loc, 'issue': 'citation page out of range', 'page': page})
    for i, v in enumerate(x['invoices']):
        lines = v['line_items']
        amounts = [dec(l['net_amount']) for l in lines if l['net_amount'] is not None]
        total_lines = sum(amounts, Decimal(0))
        subtotal = v['subtotal_amount']
        header_calc = None
        if subtotal is not None and v['tax_amount'] is not None:
            header_calc = dec(subtotal) + dec(v['tax_amount']) - dec(v['discount_amount'] or 0) - dec(v['withholding_tax_amount'] or 0)
        r = {'document': d['id'], 'invoice_index': i, 'invoice_number': v['invoice_number'],
             'type': v['invoice_type'], 'pages': [v['start_page'], v['end_page']],
             'currency': v['currency'], 'total': v['total_amount'], 'amount_due': v['amount_due'],
             'line_count': len(lines), 'line_net_count': len(amounts), 'line_net_sum': str(total_lines),
             'subtotal': subtotal, 'line_sum_minus_subtotal': str(total_lines-dec(subtotal)) if subtotal is not None else None,
             'simple_header_formula': str(header_calc) if header_calc is not None else None,
             'simple_header_minus_total': str(header_calc-dec(v['total_amount'])) if header_calc is not None and v['total_amount'] is not None else None}
        records.append(r)
        if not (1 <= v['start_page'] <= v['end_page'] <= d['pages']):
            issues.append({'path': d['id'], 'issue': 'invoice page range invalid'})

counts = {'documents': len(inventory), 'pages': sum(d['pages'] for d in inventory),
          'invoice_records': len(records), 'credit_records': sum(r['type']=='credit_note' for r in records),
          'line_records': sum(r['line_count'] for r in records),
          'classifications': dict(Counter(d['type'] for d in inventory)),
          'syntax_type_date_consistency_issues': len(issues), 'citations': dict(citation_stats)}
result = {'scope': 'Schema syntax and arithmetic diagnostics only. Neither complete source accuracy nor customer acceptance.',
          'counts': counts, 'issues': issues, 'records': records}
(HERE/'checks.json').write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n')
print(json.dumps(counts, indent=2))
print('Issues', json.dumps(issues))
print('Line/subtotal differences:', [(r['document'], r['invoice_number'], r['line_sum_minus_subtotal']) for r in records if r['line_sum_minus_subtotal'] is not None and abs(dec(r['line_sum_minus_subtotal'])) > Decimal('.01')])
print('Header differences:', [(r['document'],r['simple_header_minus_total']) for r in records if r['simple_header_minus_total'] is not None and abs(dec(r['simple_header_minus_total'])) > Decimal('.01')])
