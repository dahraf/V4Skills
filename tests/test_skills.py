"""Risk-focused tests for a no-network, no-overwrite pilot skill installer."""
from pathlib import Path
import shutil
import tempfile
import unittest
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from skills import install  # noqa: E402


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

    def test_apply_copies_both_verified_skills(self):
        install(self.repo, self.dest, [], True)
        self.assertTrue((self.dest / 'v4-task-planning/SKILL.md').is_file())
        self.assertTrue((self.dest / 'v4-ui-audit/SKILL.md').is_file())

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


if __name__ == '__main__':
    unittest.main()
