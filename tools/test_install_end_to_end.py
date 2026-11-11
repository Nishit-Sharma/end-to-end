import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import install_end_to_end as installer


class SelectiveInstallTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.repo = self.root / 'repo'
        self.package = self.repo / 'skills/end-to-end'
        self.package.mkdir(parents=True)
        (self.package / 'SKILL.md').write_text('# End to end\n')
        (self.package / 'scripts').mkdir()
        (self.package / 'scripts/check.py').write_text('print("example")\n')
        (self.package / 'scripts/check.py').chmod(0o755)
        self.manifest()
        self.destination = self.root / 'home/.agents/skills'

    def manifest(self):
        files, _ = installer.snapshot(self.package)
        (self.repo / 'end-to-end-manifest.json').write_text(json.dumps(
            {'schema': 1, 'package': 'end-to-end', 'files': files}))

    def test_preview_writes_nothing(self):
        result = installer.install(self.repo, self.destination)
        self.assertEqual(result['action'], 'install')
        self.assertFalse(self.destination.exists())

    def test_install_isolated_and_idempotent(self):
        installer.install(self.repo, self.destination, True)
        self.assertEqual(installer.snapshot(self.package)[0], installer.snapshot(self.destination/'end-to-end')[0])
        mtimes = {p: p.stat().st_mtime_ns for p in self.destination.rglob('*')}
        self.assertEqual(installer.install(self.repo, self.destination, True)['action'], 'unchanged')
        self.assertEqual(mtimes, {p: p.stat().st_mtime_ns for p in self.destination.rglob('*')})
        self.assertEqual([p.name for p in self.destination.iterdir()], ['end-to-end'])

    def test_existing_different_skill_preserved(self):
        target = self.destination / 'end-to-end'
        target.mkdir(parents=True)
        (target/'SKILL.md').write_text('User edits')
        with self.assertRaisesRegex(ValueError, 'preserved unchanged'):
            installer.install(self.repo, self.destination, True)
        self.assertEqual((target/'SKILL.md').read_text(), 'User edits')

    def test_unrelated_skill_preserved(self):
        other = self.destination/'custom'
        other.mkdir(parents=True)
        (other/'SKILL.md').write_text('Keep')
        installer.install(self.repo, self.destination, True)
        self.assertEqual((other/'SKILL.md').read_text(), 'Keep')

    def test_source_tamper_missing_and_extra_files_rejected(self):
        for change in ['tamper', 'missing', 'extra']:
            with self.subTest(change=change):
                entry = self.package/'SKILL.md'
                entry.write_text('# End to end\n')
                if change == 'tamper': entry.write_text('Changed')
                elif change == 'missing': entry.unlink()
                else: (self.package/'extra.txt').write_text('Unexpected')
                with self.assertRaisesRegex(ValueError, 'differs from manifest'):
                    installer.install(self.repo, self.destination, True)
                self.assertFalse(self.destination.exists())

    def test_source_symlink_rejected(self):
        (self.package/'link').symlink_to('SKILL.md')
        with self.assertRaisesRegex(ValueError, 'Symlink'):
            installer.install(self.repo, self.destination, True)

    def test_destination_symlink_preserved(self):
        self.destination.mkdir(parents=True)
        (self.destination/'end-to-end').symlink_to(self.package)
        with self.assertRaisesRegex(ValueError, 'Symlink'):
            installer.install(self.repo, self.destination, True)
        self.assertTrue((self.destination/'end-to-end').is_symlink())

    def test_parent_symlink_rejected(self):
        alias = self.root/'alias'
        alias.symlink_to(self.root/'home')
        with self.assertRaisesRegex(ValueError, 'Symlink'):
            installer.install(self.repo, alias/'skills', True)
        self.assertFalse((self.root/'home').exists())

    def test_overlap_rejected(self):
        with self.assertRaisesRegex(ValueError, 'overlaps'):
            installer.install(self.repo, self.repo/'skills', True)
        with self.assertRaisesRegex(ValueError, 'overlaps'):
            installer.install(self.repo, self.package/'nested', True)

    def test_manifest_traversal_rejected(self):
        manifest = self.repo/'end-to-end-manifest.json'
        data = json.loads(manifest.read_text())
        data['files']['../outside'] = {'sha256': '0'*64, 'executable': False}
        manifest.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'Unsafe'):
            installer.verified_package(self.repo)

    def test_source_nonregular_rejected(self):
        import os
        os.mkfifo(self.package/'pipe')
        with self.assertRaisesRegex(ValueError, 'Non-regular'):
            installer.verified_package(self.repo)

    def blocked_directory(self, root):
        import os
        hidden = root / 'unreadable'
        hidden.mkdir()
        (hidden / 'extra.txt').write_text('Must not silently disappear')
        original = os.scandir

        def guarded(path):
            if Path(path) == hidden:
                raise PermissionError('Cannot inspect directory')
            return original(path)

        return patch('os.scandir', side_effect=guarded)

    def test_unreadable_source_directory_fails_closed(self):
        with self.blocked_directory(self.package):
            with self.assertRaisesRegex(PermissionError, 'Cannot inspect'):
                installer.install(self.repo, self.destination, True)
        self.assertFalse(self.destination.exists())

    def test_unreadable_target_directory_fails_closed(self):
        installer.install(self.repo, self.destination, True)
        target = self.destination / 'end-to-end'
        with self.blocked_directory(target):
            with self.assertRaisesRegex(PermissionError, 'Cannot inspect'):
                installer.install(self.repo, self.destination, True)
        self.assertEqual((target / 'unreadable/extra.txt').read_text(), 'Must not silently disappear')

    def test_modes_are_verified(self):
        (self.package/'scripts/check.py').chmod(0o644)
        with self.assertRaisesRegex(ValueError, 'differs from manifest'):
            installer.verified_package(self.repo)


if __name__ == '__main__':
    unittest.main()
