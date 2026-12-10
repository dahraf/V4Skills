"""Risk-focused tests for a no-network, no-overwrite pilot skill installer."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import hashlib  # noqa: E402
import importlib.util  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
from contextlib import redirect_stdout  # noqa: E402

from skills import RECEIPT, install, resolve_target, uninstall, verify  # noqa: E402


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.repo = self.base / 'repo'
        shutil.copytree(ROOT / 'skills', self.repo / 'skills')
        (self.repo / 'manifests').mkdir()
        shutil.copy2(ROOT / 'manifests/skills.lock.json', self.repo / 'manifests/skills.lock.json')
        self.dest = self.base / 'target'

    def test_dry_run_leaves_target_unmodified(self):
        install(self.repo, self.dest, [], False)
        self.assertFalse(self.dest.exists())

    def test_apply_copies_all_verified_pilot_skills(self):
        install(self.repo, self.dest, [], True)
        self.assertTrue((self.dest / 'v4-task-planning/SKILL.md').is_file())
        self.assertTrue((self.dest / 'v4-ui-audit/SKILL.md').is_file())
        self.assertTrue((self.dest / 'v4-graphify-workflow/SKILL.md').is_file())
        self.assertTrue((self.dest / 'visual-design-qa-loop/SKILL.md').is_file())

    def test_collision_is_fail_closed(self):
        (self.dest / 'v4-ui-audit').mkdir(parents=True)
        with self.assertRaises(FileExistsError):
            install(self.repo, self.dest, [], True)
        self.assertFalse((self.dest / 'v4-task-planning').exists())

    def test_modified_source_is_rejected(self):
        with (self.repo / 'skills/v4-ui-audit/SKILL.md').open('a') as f:
            f.write('tampered\\n')
        with self.assertRaisesRegex(ValueError, 'Hash mismatch'):
            install(self.repo, self.dest, [], True)
        self.assertFalse(self.dest.exists())

    def test_source_symlink_is_rejected(self):
        p = self.repo / 'skills/v4-ui-audit/SKILL.md'
        content = p.read_text()
        p.unlink()
        external = self.base / 'outside'
        external.write_text(content)
        p.symlink_to(external)
        with self.assertRaisesRegex(ValueError, 'symlinks'):
            install(self.repo, self.dest, [], True)
        self.assertFalse(self.dest.exists())

    def test_unknown_skill_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Unknown skill'):
            install(self.repo, self.dest, ['not-a-skill'], True)

    def test_target_parent_symlink_is_rejected(self):
        outside = self.base / 'outside'
        outside.mkdir()
        link = self.base / 'linked'
        link.symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'parents may not be symlinks'):
            install(self.repo, link / 'skills', [], True)
        self.assertEqual(list(outside.iterdir()), [])

    def test_symlinked_skill_root_is_rejected(self):
        actual = self.base / 'actual-skills'
        (self.repo / 'skills').rename(actual)
        (self.repo / 'skills').symlink_to(actual, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'Skill root may not be a symlink'):
            install(self.repo, self.dest, [], True)
        self.assertFalse(self.dest.exists())

    def test_partial_install_is_rolled_back(self):
        real_copy = shutil.copy2
        calls = 0

        def fail_second(*args, **kwargs):
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError('synthetic copy failure')
            return real_copy(*args, **kwargs)

        with patch('skills.shutil.copy2', side_effect=fail_second):
            with self.assertRaisesRegex(OSError, 'synthetic copy failure'):
                install(self.repo, self.dest, [], True)
        self.assertEqual(list(self.dest.iterdir()), [])

    def test_apply_requires_explicit_target(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / 'scripts/skills.py'), '--apply'],
            text=True, capture_output=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('--apply requires an explicit --target', result.stderr)

    def test_apply_writes_install_receipt(self):
        install(self.repo, self.dest, ['v4-ui-audit'], True)
        receipt = json.loads((self.dest / RECEIPT).read_text())
        self.assertEqual(list(receipt['installed']), ['v4-ui-audit'])


class UninstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.dest = self.base / 'target'
        install(ROOT, self.dest, [], True)

    def test_round_trip_removes_only_recorded_skills(self):
        (self.dest / 'user-skill').mkdir()
        uninstall(self.dest, [], True)
        self.assertEqual([p.name for p in self.dest.iterdir()], ['user-skill'])

    def test_dry_run_keeps_files(self):
        uninstall(self.dest, [], False)
        self.assertTrue((self.dest / 'v4-ui-audit/SKILL.md').is_file())

    def test_edited_skill_is_not_removed(self):
        with (self.dest / 'v4-ui-audit/SKILL.md').open('a') as f:
            f.write('local note\n')
        with self.assertRaisesRegex(ValueError, 'edited after install'):
            uninstall(self.dest, [], True)
        self.assertTrue((self.dest / 'v4-task-planning/SKILL.md').is_file())

    def test_extra_file_blocks_removal(self):
        (self.dest / 'v4-ui-audit/notes.md').write_text('mine')
        with self.assertRaisesRegex(ValueError, 'did not install'):
            uninstall(self.dest, ['v4-ui-audit'], True)

    def test_unrecorded_skill_is_left_alone(self):
        (self.dest / 'user-skill').mkdir()
        with self.assertRaisesRegex(ValueError, 'not installed by V4Skills'):
            uninstall(self.dest, ['user-skill'], True)


class VerifyAndAdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.repo = self.base / 'repo'
        for part in ('skills', 'manifests', 'adapters', 'registry'):
            shutil.copytree(ROOT / part, self.repo / part)

    def errors(self):
        return [p for p in verify(self.repo) if not p.startswith('catalog check skipped')]

    def test_repository_verifies_clean(self):
        self.assertEqual(self.errors(), [])

    def test_frontmatter_name_mismatch_is_reported(self):
        lock_path = self.repo / 'manifests/skills.lock.json'
        skill = self.repo / 'skills/v4-ui-audit/SKILL.md'
        skill.write_text(skill.read_text().replace('name: v4-ui-audit', 'name: other', 1))
        lock = json.loads(lock_path.read_text())
        for record in lock['skills']:
            if record['id'] == 'v4-ui-audit':
                record['files']['SKILL.md'] = hashlib.sha256(skill.read_bytes()).hexdigest()
        lock_path.write_text(json.dumps(lock))
        self.assertTrue(any('frontmatter name' in e for e in self.errors()))

    def test_unpinned_skill_directory_is_reported(self):
        (self.repo / 'skills/new-skill').mkdir()
        self.assertTrue(any('not pinned' in e for e in self.errors()))

    def test_bad_adapter_is_reported(self):
        (self.repo / 'adapters/codex.json').write_text('{"schema_version": 1, "id": "codex"}')
        self.assertTrue(any('missing' in e for e in self.errors()))

    @unittest.skipUnless(importlib.util.find_spec('yaml'), 'PyYAML not installed')
    def test_locked_skill_missing_from_catalog_is_reported(self):
        catalog = self.repo / 'registry/catalog.yaml'
        catalog.write_text(catalog.read_text().replace('  - id: v4-task-planning\n', '  - id: renamed-planning\n', 1))
        found = self.errors()
        self.assertTrue(any('v4-task-planning has no catalog entry' in e for e in found))
        self.assertTrue(any('renamed-planning is not pinned' in e for e in found))

    def test_agent_targets(self):
        home = Path.home()
        self.assertEqual(resolve_target(self.repo, None, 'claude-code', None), home / '.claude/skills')
        self.assertEqual(resolve_target(self.repo, None, 'codex', self.base), self.base / '.agents/skills')
        self.assertEqual(resolve_target(self.repo, None, None, None), home / '.agents/skills')
        with self.assertRaisesRegex(ValueError, 'Unknown agent'):
            resolve_target(self.repo, None, 'nope', None)

    def test_same_id_in_other_agent_directory_warns(self):
        (self.base / '.claude/skills/v4-ui-audit').mkdir(parents=True)
        out = io.StringIO()
        with redirect_stdout(out):
            install(self.repo, self.base / '.agents/skills', ['v4-ui-audit'], False, self.base)
        self.assertIn('WARNING: v4-ui-audit already exists', out.getvalue())


if __name__ == '__main__':
    unittest.main()
