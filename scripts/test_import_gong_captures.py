"""Guard regressions for transcript completeness and account assignment."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

import import_gong_captures as importer


class CaptureGuards(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.original_root = importer.ROOT
        importer.ROOT = self.root
        self.stage = self.root / '.sync'
        self.stage.mkdir()
        self.accounts = {'example': {'path': 'opportunities/example'}}
        account = self.root / 'opportunities/example'
        account.mkdir(parents=True)
        for name in ('AGENTS.md', 'INDEX.md', 'CURRENT.md'):
            (account / name).write_text('# Preserved account\n')
        body = '[00:01] Customer: Café invoice.\n[00:04] Seller: Thank you.'
        full = '# Example\n\n' + body
        self.match = {'salesforce_account_id': '001example'}
        self.discovery = {'pagination_exhausted': True, 'project_slugs': ['example'],
                          'verified': [{'id': '123', 'slug': 'example', 'match': self.match, 'synced_at': 100}]}
        self.capture = {'call_id': '123', 'slug': 'example', 'match': self.match,
                        'metadata': {'id': '123', 'account_id': '001example', 'synced_at': 100},
                        'transcript_text': full, 'request': {'call_id': '123'},
                        'chunk_stats': {'text_characters': len(body) - 1, 'chunk_count': 2, 'first_idx': 0, 'last_idx': 1},
                        'original_body_characters': len(body), 'original_transcript_sha256': importer.digest(full),
                        'redaction_count': 0}

    def tearDown(self):
        importer.ROOT = self.original_root
        self.temp.cleanup()

    def check(self, record=None, discovery=None):
        (self.stage / '123.json').write_text(json.dumps(record or self.capture))
        return importer.preflight(self.stage, discovery or self.discovery, self.accounts)

    def test_unicode_full_capture(self):
        records = self.check()
        self.assertEqual(len(records[0][1]), 2)

    def test_truncated_capture_is_blocked(self):
        record = copy.deepcopy(self.capture)
        record['original_body_characters'] -= 1
        with self.assertRaisesRegex(ValueError, 'Incomplete source'):
            self.check(record)

    def test_changed_crm_assignment_is_blocked(self):
        record = copy.deepcopy(self.capture)
        record['metadata']['account_id'] = '001other'
        with self.assertRaisesRegex(ValueError, 'CRM account changed'):
            self.check(record)

    def test_range_limited_response_is_blocked(self):
        record = copy.deepcopy(self.capture)
        record['request']['from_s'] = 60
        with self.assertRaisesRegex(ValueError, 'range-limited'):
            self.check(record)

    def test_new_account_requires_new_discovery(self):
        discovery = copy.deepcopy(self.discovery)
        discovery['project_slugs'] = []
        with self.assertRaisesRegex(ValueError, 'Account inventory changed'):
            self.check(discovery=discovery)

    def test_existing_import_cannot_disappear(self):
        registry = self.root / 'opportunities/example/sources/gong-index.json'
        registry.parent.mkdir()
        registry.write_text(json.dumps({'calls': [{'call_id': '456'}]}))
        with self.assertRaisesRegex(ValueError, 'omit previously imported'):
            self.check()

    def test_reconciled_context_survives_unchanged_import(self):
        path = self.root / 'opportunities/example/CURRENT.md'
        original = 'Customer did not attend. Manually reconciled from full transcript.\n'
        path.write_text(original)
        changed = []
        importer.append_evidence(path, 'Uncorrected provider summary', changed, 'same-source', False)
        self.assertEqual(path.read_text(), original)
        self.assertEqual(changed, [])

    def test_changed_source_appends_without_replacing_context(self):
        path = self.root / 'opportunities/example/CURRENT.md'
        original = 'Existing dated correction.\n'
        path.write_text(original)
        changed = []
        importer.append_evidence(path, 'New dated evidence', changed, 'new-source', True)
        once = path.read_text()
        self.assertTrue(once.startswith(original))
        self.assertIn('New dated evidence', once)
        importer.append_evidence(path, 'New dated evidence', changed, 'new-source', True)
        self.assertEqual(path.read_text(), once)
        self.assertEqual(len(changed), 1)


if __name__ == '__main__':
    unittest.main()
