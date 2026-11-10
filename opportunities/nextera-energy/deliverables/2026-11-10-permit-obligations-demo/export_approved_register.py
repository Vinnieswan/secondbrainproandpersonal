#!/usr/bin/env python3
"""Flatten only a specialist-approved Atlas payload; preserve raw provenance.
Usage: python3 export_approved_register.py approved_payload.json output_directory
Input is the approved_export_payload cell, not the entire raw table export.
"""
import json
import sys
from pathlib import Path

def export(payload, destination):
    if not isinstance(payload, dict) or payload.get('release_status') != 'specialist_approved_for_transfer':
        raise ValueError('Refusing export: both specialist gates must approve the payload first.')
    docs = payload.get('source_documents')
    if not isinstance(docs, list) or not docs:
        raise ValueError('Refusing export: source_documents is missing or empty.')
    supplied = payload.get('supplied_owner_schedule') or []
    register = []
    for document_index, doc in enumerate(docs):
        for item_index, obligation in enumerate(doc.get('obligations') or []):
            if not isinstance(obligation, dict):
                raise ValueError('Unexpected obligation format; preserve input and inspect it.')
            matches = [entry for entry in supplied if
                       entry.get('document_title') == doc.get('document_title') and
                       entry.get('document_version') == doc.get('document_version') and
                       entry.get('provision_id') == obligation.get('provision_id') and
                       entry.get('item_index') == item_index]
            if len(matches) > 1:
                raise ValueError('Ambiguous owner/schedule match; specialist review required.')
            row = dict(obligation)
            row.update({
                'packet_project_permit': payload.get('project_permit'),
                'source_document_index': document_index,
                'source_item_index': item_index,
                'document_title': doc.get('document_title'),
                'document_version': doc.get('document_version'),
                'permit_identifier': doc.get('permit_identifier'),
                'issuer': doc.get('issuer'),
                'document_status': doc.get('document_status'),
                'source_files': payload.get('source_files'),
                'supplied_information': matches[0] if matches else None,
                'transfer_review_status': payload['release_status'],
                'compliance_status': 'not_assessed',
            })
            register.append(row)
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=False)
    (destination / 'approved_register.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in register))
    (destination / 'unresolved_questions.json').write_text(json.dumps(payload.get('unresolved_questions') or [], indent=2, ensure_ascii=False))
    (destination / 'approved_payload_with_provenance.json').write_text(json.dumps(payload, indent=2, ensure_ascii=False))
    return len(register)

if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    try:
        count = export(json.loads(Path(sys.argv[1]).read_text()), sys.argv[2])
    except (ValueError, OSError) as error:
        raise SystemExit(str(error))
    print(f'Exported {count} reviewed requirements; compliance remains not assessed.')
