import os
from pathlib import Path
import tempfile
import unittest

import repair_links as repair


class RepairTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name).resolve()

    def plugin(self, market='vendor', app='codex', name='sample', version='2.0.0'):
        root = self.home / f'.{app}/plugins/cache/{market}/{name}/{version}'
        manifest = root / f'.{app}-plugin/plugin.json'
        manifest.parent.mkdir(parents=True)
        manifest.write_text('{}')
        return root

    def link(self, rel, target):
        p = self.home / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.symlink_to(target)
        return p

    def test_parent_repair_preserves_child_alias_and_is_idempotent(self):
        root = self.plugin()
        skill = root / 'skills/example'
        skill.mkdir(parents=True)
        (skill / 'SKILL.md').write_text('Example')
        stable = self.link('.agents/plugin-sources/codex/vendor/sample', root.parent / '1.0.0')
        child = self.link('.agents/skills/example', stable / 'skills/example')
        old_child = os.readlink(child)
        plan = repair.plan(self.home)
        self.assertEqual(plan['broken_before'], 2)
        self.assertEqual(len(plan['changes']), 1)
        self.assertEqual(len(plan['restored_by_parent']), 1)
        backup = Path(repair.apply(self.home, plan))
        self.assertTrue((backup / 'report.json').exists())
        self.assertEqual(child.resolve(), skill)
        self.assertEqual(os.readlink(child), old_child)
        self.assertEqual(repair.plan(self.home)['broken_before'], 0)
        self.assertIsNone(repair.apply(self.home, repair.plan(self.home)))

    def test_missing_alias_is_backed_up_and_valid_alias_is_untouched(self):
        root = self.plugin()
        keep = self.link('.agents/skills/keep', root)
        missing = self.link('.agents/skills/gone', root / 'skills/gone')
        old = os.readlink(missing)
        backup = Path(repair.apply(self.home, repair.plan(self.home)))
        saved = backup / 'retired/.agents/skills/gone'
        self.assertTrue(saved.is_symlink())
        self.assertEqual(os.readlink(saved), old)
        self.assertFalse(missing.is_symlink())
        self.assertEqual(os.readlink(keep), str(root))
        self.assertTrue(root.exists())

    def test_extension_replacement_keeps_exact_relative_path(self):
        root = self.home / '.cursor/extensions/vendor.extension-1.2.0-universal'
        skill = root / '.github/skills/example'
        skill.mkdir(parents=True)
        old = self.home / '.cursor/extensions/vendor.extension-1.1.0-universal/.github/skills/example'
        link = self.link('.agents/skills/example', old)
        manifest = self.home / '.agents/.skill-aggregation-manifest.tsv'
        manifest.write_text('kind\tsource\tdestination\nskill\t' + str(old) + '\t' + str(link) + '\n')
        backup = Path(repair.apply(self.home, repair.plan(self.home)))
        self.assertEqual(link.resolve(), skill)
        self.assertIn(str(skill), manifest.read_text())
        self.assertTrue((backup / manifest.name).exists())

    def test_ambiguous_marketplace_and_unrelated_skill_names_are_not_guessed(self):
        self.plugin(market='one')
        self.plugin(market='two')
        self.plugin(name='unrelated')
        missing = self.home / '.codex/plugins/cache/old/sample/1.0.0'
        self.link('.agents/plugin-sources/codex/old/sample', missing)
        plan = repair.plan(self.home)
        self.assertEqual(len(plan['changes']), 0)
        self.assertEqual(len(plan['retired']), 1)

    def test_fixture_and_external_target_are_never_promoted(self):
        root = self.plugin()
        fixture = root / 'tests/fixtures/example'
        fixture.mkdir(parents=True)
        outside = self.home / 'private'
        outside.mkdir()
        (root / 'skills').mkdir()
        (root / 'skills/example').symlink_to(outside)
        old = root.parent / '1.0.0'
        self.link('.agents/skills/fixture', old / 'tests/fixtures/example')
        self.link('.agents/skills/example', old / 'skills/example')
        plan = repair.plan(self.home)
        self.assertEqual(len(plan['changes']), 0)
        self.assertEqual(len(plan['retired']), 2)

    def test_changed_link_blocks_all_mutations_before_backup(self):
        root = self.plugin()
        first = self.link('.agents/skills/one', root.parent / '1.0.0')
        second = self.link('.agents/skills/two', root.parent / '1.0.0')
        plan = repair.plan(self.home)
        second.unlink()
        second.mkdir()
        with self.assertRaises(ValueError):
            repair.apply(self.home, plan)
        self.assertFalse(first.exists())
        self.assertFalse((self.home / '.agents/backups').exists())


if __name__ == '__main__':
    unittest.main()
