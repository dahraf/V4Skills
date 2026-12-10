"""Tests for discovery, classification, index build and search. No network."""

import json
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import catalog  # noqa: E402

NOW = datetime(2026, 12, 10, tzinfo=timezone.utc)
TAXONOMY = json.loads((ROOT / 'registry/taxonomy.json').read_text('utf-8'))


def item(full_name, description, topics=(), stars=500, license_id='MIT', pushed='2026-12-01T00:00:00Z', created='2025-01-01T00:00:00Z', archived=False):
    return {
        'full_name': full_name,
        'name': full_name.split('/')[1],
        'html_url': f'https://github.com/{full_name}',
        'description': description,
        'topics': list(topics),
        'license': {'spdx_id': license_id} if license_id else None,
        'stargazers_count': stars,
        'created_at': created,
        'pushed_at': pushed,
        'archived': archived,
    }


def record(full_name, description, topics=(), **kw):
    return catalog.record_from_item(item(full_name, description, topics, **kw), 'test', NOW)


class ClassifyTests(unittest.TestCase):
    def classify(self, *args, **kw):
        return catalog.classify(record(*args, **kw), TAXONOMY)

    def test_token_saving_tool(self):
        c = self.classify('a/squeeze', 'Context compression for AI coding agents: save tokens in Claude Code and Codex')
        self.assertIn('token-efficiency', c['tags'])
        self.assertEqual(c['category'], 'ai-agents')
        self.assertIn('claude-code', c['agents'])
        self.assertIn('codex', c['agents'])

    def test_memory_and_learning(self):
        c = self.classify('a/mem', 'Persistent memory layer so your agent learns from past sessions')
        self.assertIn('memory-learning', c['tags'])

    def test_mcp_server_from_topic(self):
        c = self.classify('a/browser', 'Drive Chrome with Playwright', topics=['mcp-server'])
        self.assertEqual(c['kind'], 'mcp-server')
        self.assertIn('browser-automation', c['tags'])
        self.assertIn('any-mcp-client', c['agents'])

    def test_skill_collection_from_topic(self):
        c = self.classify('a/design', 'Design taste for agents', topics=['agent-skills'])
        self.assertEqual(c['kind'], 'skill-collection')
        self.assertIn('any-agent-skills', c['agents'])

    def test_awesome_list_is_directory(self):
        self.assertEqual(self.classify('a/awesome-claude-code', 'Curated list for Claude Code')['kind'], 'directory')

    def test_coding_agent_needs_model_key(self):
        c = self.classify('a/cli', 'The open source coding agent for your terminal')
        self.assertEqual(c['kind'], 'coding-agent')
        self.assertEqual(c['category'], 'software-engineering')
        self.assertEqual(c['cost'], 'free-byok')

    def test_missing_license_is_unknown_cost(self):
        self.assertEqual(self.classify('a/x', 'An agent skill', license_id=None)['cost'], 'unknown')

    def test_auth_token_is_not_token_saving(self):
        self.assertNotIn('token-efficiency', self.classify('a/x', 'Agent that refreshes an OAuth token')['tags'])

    def test_relevance_filter(self):
        self.assertFalse(catalog.is_relevant(record('a/awesome-go', 'A curated list of Go frameworks'), TAXONOMY))
        self.assertTrue(catalog.is_relevant(record('a/x', 'An LLM agent for reviews'), TAXONOMY))

    def test_untrusted_description_is_cleaned(self):
        r = record('a/x', 'line one\n\x1b[31mred\x07 ' + 'x' * 400)
        self.assertNotIn('\n', r['description'])
        self.assertNotIn('\x1b', r['description'])
        self.assertLessEqual(len(r['description']), 300)


class RepoFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for part in ('registry', 'skills', 'manifests'):
            shutil.copytree(ROOT / part, self.root / part)
        (self.root / 'registry/discovered.json').unlink(missing_ok=True)
        (self.root / 'registry/overrides.json').write_text(json.dumps({'exclude': ['a/blocked'], 'records': {'a/fixme': {'kind': 'cli-tool'}}}))


class DiscoverTests(RepoFixture):
    def test_filters_dedupes_and_records_queries(self):
        (self.root / 'registry/discovery.json').write_text(json.dumps({
            'defaults': {'min_stars': 10, 'max_age_days': 365, 'pages': 1},
            'queries': [{'q': 'topic:one'}, {'q': 'topic:two'}],
            'seeds': ['seed/agent'],
        }))
        calls = []

        def fake_search(query, page):
            calls.append(query)
            if query.startswith('repo:'):
                return {'items': [item('seed/agent', 'A coding agent', stars=3)]}
            return {'items': [
                item('a/keep', 'LLM agent skills'),
                item('a/old', 'LLM agent', pushed='2024-01-01T00:00:00Z'),
                item('a/archived', 'LLM agent', archived=True),
                item('a/blocked', 'LLM agent'),
            ]}

        data = catalog.discover(self.root, search=fake_search, now=NOW, pause=0)
        ids = [r['id'] for r in data['resources']]
        self.assertEqual(ids, ['gh:a/keep', 'gh:seed/agent'])
        self.assertEqual(data['resources'][0]['discovered_via'], ['topic:one', 'topic:two'])
        self.assertTrue(all('archived:false' in q for q in calls if not q.startswith('repo:')))


class BuildAndFindTests(RepoFixture):
    def setUp(self):
        super().setUp()
        resources = [
            record('a/squeeze', 'Save tokens: context compression for Claude Code', stars=900),
            record('a/mem', 'Persistent memory so agents learn across sessions', stars=5000),
            record('a/awesome-go', 'A curated list of Go frameworks', stars=99999),
            record('a/fixme', 'An agent skill for docs'),
            record('a/hype', 'An agent that does everything', stars=900000, created='2026-11-01T00:00:00Z'),
        ]
        catalog.write_json(self.root / 'registry/discovered.json', {'schema_version': 1, 'resources': resources})
        self.index = catalog.build(self.root, now=NOW)
        self.ids = {r['id']: r for r in self.index['resources']}

    def test_build_filters_overrides_and_flags(self):
        self.assertNotIn('gh:a/awesome-go', self.ids)
        self.assertEqual(self.ids['gh:a/fixme']['kind'], 'cli-tool')
        self.assertTrue(any('rapid-star-growth' in f for f in self.ids['gh:a/hype']['flags']))
        if catalog_has_yaml():
            self.assertEqual(self.ids['v4skills:find-agent-skills']['status'], 'pilot')

    def test_outputs_written(self):
        out = self.root / 'index'
        self.assertEqual(json.loads((out / 'index.json').read_text())['counts']['total'], len(self.index['resources']))
        self.assertTrue((out / 'tags/token-efficiency.json').is_file())
        self.assertTrue((out / 'README.md').read_text().startswith('# V4Skills index'))
        self.assertTrue(any((out / 'categories').glob('*.md')))

    def test_find_english_and_persian(self):
        english = catalog.find(self.index, TAXONOMY, ['save', 'tokens'])
        self.assertEqual(english[0]['id'], 'gh:a/squeeze')
        persian = catalog.find(self.index, TAXONOMY, ['کاهش', 'مصرف', 'توکن'])
        self.assertEqual(persian[0]['id'], 'gh:a/squeeze')
        memory = catalog.find(self.index, TAXONOMY, ['حافظه'])
        self.assertEqual(memory[0]['id'], 'gh:a/mem')

    def test_find_filters(self):
        self.assertTrue(all('memory-learning' in r['tags'] for r in catalog.find(self.index, TAXONOMY, [], tag='memory-learning')))
        self.assertEqual(catalog.find(self.index, TAXONOMY, ['nothing-matches-this']), [])


def catalog_has_yaml():
    try:
        import yaml  # noqa: F401
    except ImportError:
        return False
    return True


class CommittedIndexTests(unittest.TestCase):
    def test_committed_index_matches_taxonomy(self):
        index = json.loads((ROOT / 'index/index.json').read_text('utf-8'))
        for r in index['resources']:
            self.assertIn(r['kind'], TAXONOMY['kinds'], r['id'])
            self.assertIn(r['category'], TAXONOMY['categories'], r['id'])
            self.assertTrue(set(r['tags']) <= set(TAXONOMY['tags']), r['id'])
            self.assertTrue(set(r['agents']) <= set(TAXONOMY['agents']), r['id'])
            if r['id'].startswith('gh:'):
                self.assertNotIn(r['status'], ('approved', 'pilot'), r['id'])

    def test_tag_categories_exist(self):
        for tag, spec in TAXONOMY['tags'].items():
            self.assertIn(spec['category'], TAXONOMY['categories'], tag)


if __name__ == '__main__':
    unittest.main()
