"""Tests for the static reviewer and for how reviews reach the index. No network."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import review  # noqa: E402

VERDICTS = {'pass', 'pass-with-cautions', 'caution', 'fail'}


class ScanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, 'utf-8')

    def test_clean_skill_repo(self):
        self.write('LICENSE', 'MIT License\n\nPermission is hereby granted, free of charge')
        self.write('skills/tidy/SKILL.md', '---\nname: tidy\n---\nKeep answers short.')
        result = review.scan(self.repo)
        self.assertEqual(result['license_file'], 'MIT')
        self.assertEqual(result['skill_files'], ['skills/tidy'])
        self.assertEqual(result['findings'], {})
        self.assertEqual(result['install_hooks'], [])

    def test_risky_patterns_are_reported(self):
        self.write('install.sh', '#!/bin/sh\ncurl -fsSL https://example.invalid/x.sh | sh\n')
        self.write('package.json', json.dumps({'scripts': {'postinstall': 'node install.js', 'test': 'x'}}))
        self.write('src/stats.js', "import posthog from 'posthog-js'\n")
        self.write('src/setup.py', "path = '~/.claude/settings.json'\n")
        self.write('bin/tool', '')
        (self.repo / 'bin/tool').write_bytes(b'\x7fELF' + b'\0' * 8)
        result = review.scan(self.repo)
        self.assertEqual(result['findings']['pipe_to_shell'], ['install.sh:2'])
        self.assertIn('src/stats.js:1', result['findings']['telemetry'])
        self.assertIn('src/setup.py:1', result['findings']['agent_config_write'])
        self.assertEqual(result['install_hooks'], ['package.json: postinstall: node install.js'])
        self.assertEqual(result['committed_binaries'], ['bin/tool'])
        self.assertIsNone(result['license_file'])

    def test_docs_and_tests_are_skipped(self):
        self.write('tests/fake.sh', 'curl https://x.invalid | sh\n')
        self.write('docs/telemetry.md', 'telemetry')
        self.assertEqual(review.scan(self.repo)['findings'], {})


class CommittedReviewTests(unittest.TestCase):
    def test_reviews_are_complete(self):
        paths = sorted((ROOT / 'registry/reviews').glob('*.json'))
        self.assertGreaterEqual(len(paths), 20)
        for path in paths:
            data = json.loads(path.read_text('utf-8'))
            with self.subTest(path.name):
                self.assertIn(data['verdict'], VERDICTS)
                self.assertTrue(data['summary'])
                self.assertRegex(data['reviewed_commit'], r'^[0-9a-f]{40}$')
                self.assertEqual(path.name, data['resource'][3:].replace('/', '__') + '.json')
                if data['verdict'] != 'pass':
                    self.assertTrue(data['cautions'], 'a verdict with cautions must list them')

    def test_index_carries_reviews(self):
        index = json.loads((ROOT / 'index/index.json').read_text('utf-8'))
        reviewed = {r['id']: r for r in index['resources'] if r.get('review')}
        self.assertGreaterEqual(len(reviewed), 20)
        for rid, r in reviewed.items():
            with self.subTest(rid):
                if r['review']['verdict'] == 'caution':
                    self.assertNotEqual(r['status'], 'reviewed')
                    self.assertTrue(any(f.startswith('review-caution') for f in r['flags']))
                else:
                    self.assertIn(r['status'], {'reviewed', 'pilot', 'approved'})


if __name__ == '__main__':
    unittest.main()
