"""Tests for the V4Skills MCP server and plugin packaging. No network."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'plugin' / 'server'))
import mcp_server  # noqa: E402


class ProtocolTests(unittest.TestCase):
    def setUp(self):
        mcp_server._index = None

    def call(self, method, params=None, msg_id=1):
        return mcp_server.handle({'jsonrpc': '2.0', 'id': msg_id, 'method': method, 'params': params or {}})

    def test_initialize_negotiates_legacy_version(self):
        result = self.call('initialize', {'protocolVersion': '2025-06-18'})['result']
        self.assertEqual(result['protocolVersion'], '2025-06-18')
        self.assertIn('tools', result['capabilities'])
        unknown = self.call('initialize', {'protocolVersion': '1999-01-01'})['result']
        self.assertEqual(unknown['protocolVersion'], mcp_server.LEGACY_VERSIONS[0])

    def test_discover_lists_versions(self):
        self.assertIn('2026-07-28', self.call('server/discover')['result']['supportedVersions'])

    def test_notifications_get_no_response(self):
        self.assertIsNone(mcp_server.handle({'jsonrpc': '2.0', 'method': 'notifications/initialized'}))

    def test_tools_are_read_only(self):
        tools = self.call('tools/list')['result']['tools']
        self.assertEqual({t['name'] for t in tools}, {'search_resources', 'list_use_cases', 'get_resource'})
        self.assertTrue(all(t['annotations']['readOnlyHint'] for t in tools))

    def test_search_in_persian(self):
        result = self.call('tools/call', {'name': 'search_resources', 'arguments': {'query': 'حافظه', 'limit': 3}})['result']
        self.assertFalse(result['isError'])
        data = result['structuredContent']
        self.assertEqual(data['count'], 3)
        self.assertTrue(all('memory-learning' in r['tags'] for r in data['results']))
        self.assertIn('untrusted', data['notice'])

    def test_bad_filter_is_a_tool_error(self):
        result = self.call('tools/call', {'name': 'search_resources', 'arguments': {'kind': 'nope'}})['result']
        self.assertTrue(result['isError'])

    def test_unknown_tool_and_method(self):
        self.assertEqual(self.call('tools/call', {'name': 'rm_rf'})['error']['code'], -32602)
        self.assertEqual(self.call('do/something')['error']['code'], -32601)

    def test_get_resource_by_url(self):
        data = self.call('tools/call', {'name': 'get_resource', 'arguments': {'id': 'https://github.com/obra/superpowers'}})['result']['structuredContent']
        self.assertEqual(data['resource']['id'], 'gh:obra/superpowers')

    def test_stdio_round_trip(self):
        lines = [
            {'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {'protocolVersion': '2025-11-25'}},
            {'jsonrpc': '2.0', 'method': 'notifications/initialized'},
            {'jsonrpc': '2.0', 'id': 2, 'method': 'tools/list'},
        ]
        out = subprocess.run([sys.executable, str(ROOT / 'plugin/server/mcp_server.py')], input='\n'.join(json.dumps(m) for m in lines) + '\nnot json\n',
                             text=True, capture_output=True, check=True, timeout=30)
        replies = [json.loads(line) for line in out.stdout.splitlines()]
        self.assertEqual([r.get('id') for r in replies], [1, 2, None])
        self.assertEqual(replies[2]['error']['code'], -32700)


class IndexLoadingTests(unittest.TestCase):
    def setUp(self):
        mcp_server._index = None
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.addCleanup(setattr, mcp_server, '_index', None)
        self.env = patch.dict(os.environ, {'CLAUDE_PLUGIN_DATA': self.temp.name}, clear=False)
        self.env.start()
        self.addCleanup(self.env.stop)
        os.environ.pop('V4SKILLS_INDEX', None)

    def test_downloads_and_caches_when_outside_a_checkout(self):
        fake = {'schema_version': 1, 'taxonomy': {}, 'resources': [], 'counts': {}}
        with patch.object(mcp_server, '__file__', str(Path(self.temp.name) / 'a/b/server.py')):
            data = mcp_server.load_index(fetch=lambda: fake)
        self.assertEqual(data, fake)
        self.assertTrue((Path(self.temp.name) / 'index.json').is_file())

    def test_offline_without_cache_is_a_clear_error(self):
        def offline():
            raise OSError('no network')
        with patch.object(mcp_server, '__file__', str(Path(self.temp.name) / 'a/b/server.py')):
            with self.assertRaisesRegex(RuntimeError, 'Could not load'):
                mcp_server.load_index(fetch=offline)

    def test_rejects_unexpected_format(self):
        self.assertFalse(mcp_server.valid({'resources': []}))


class PackagingTests(unittest.TestCase):
    def test_plugin_skill_matches_canonical_skill(self):
        self.assertEqual((ROOT / 'plugin/skills/find-agent-skills/SKILL.md').read_bytes(), (ROOT / 'skills/find-agent-skills/SKILL.md').read_bytes())

    def test_manifests_parse_and_point_inside_plugin(self):
        market = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text())
        self.assertEqual(market['plugins'][0]['source'], './plugin')
        plugin = json.loads((ROOT / 'plugin/.claude-plugin/plugin.json').read_text())
        self.assertEqual(plugin['name'], market['plugins'][0]['name'])
        servers = json.loads((ROOT / 'plugin/.mcp.json').read_text())
        self.assertIn('${CLAUDE_PLUGIN_ROOT}/server/mcp_server.py', servers['v4skills']['args'])


if __name__ == '__main__':
    unittest.main()
