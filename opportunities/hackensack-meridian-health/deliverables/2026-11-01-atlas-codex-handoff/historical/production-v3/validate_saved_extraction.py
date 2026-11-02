"""Independent local JSON Schema check; the Atlas formulas are separate runtime checks.

Usage: python validate_saved_extraction.py extraction-by-field-name.json
This does not validate clinical truth or approve an order.
"""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parent
def normalize(value):
 if isinstance(value,list): return [normalize(v) for v in value]
 if isinstance(value,dict):
  if 'value' in value and set(value) <= {'value','citations'}:
   return normalize(value['value'])
  return {k:normalize(v) for k,v in value.items()}
 return value

if __name__=='__main__':
 schema=json.loads((ROOT/'physician-order.schema.v3.json').read_text())
 Draft202012Validator.check_schema(schema)
 data=normalize(json.loads(Path(sys.argv[1]).read_text()))
 errors=[{'path':'/'+ '/'.join(map(str,e.absolute_path)), 'message':e.message} for e in Draft202012Validator(schema).iter_errors(data)]
 report={'schema_valid':not errors,'errors':errors,'clinical_correctness':'not assessed','human_review_required':True}
 target=Path(sys.argv[1]).with_suffix('.validation.json')
 target.write_text(json.dumps(report,indent=2))
 print(json.dumps({'schema_valid':not errors,'error_count':len(errors),'report':str(target)},indent=2))
 sys.exit(1 if errors else 0)
