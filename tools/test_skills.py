import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT=Path(__file__).with_name('skills.py')
spec=importlib.util.spec_from_file_location('skills',SCRIPT)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

class ExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.home=self.root/'home';self.home.mkdir();self.repo=self.root/'export'
        self.skill=self.home/'.codex/skills/example';self.skill.mkdir(parents=True)
        (self.skill/'SKILL.md').write_text('---\nname: example\ndescription: A fixture skill\n---\nUse scripts/check.py.\n')
        (self.skill/'scripts').mkdir();(self.skill/'scripts/check.py').write_text('print("check")\n')
        (self.skill/'scripts/check.py').chmod(0o755)
        (self.skill/'LICENSE.txt').write_text('Fixture license notice\n')
        self.alias=self.home/'.claude/skills/alias';self.alias.parent.mkdir(parents=True)
        self.alias.symlink_to(self.skill,target_is_directory=True)
        self.shared=self.home/'.agents/skills';self.shared.mkdir(parents=True)
        outside=self.root/'private';outside.mkdir();(outside/'SKILL.md').write_text('Do not copy this')
        (self.shared/'outside').symlink_to(outside)
        (self.shared/'missing').symlink_to(self.home/'.codex/plugins/cache/missing')
        (self.skill/'.env').write_text('SECRET=do-not-copy')
        (self.skill/'auth.json').write_text('{"auth":"do-not-copy"}')
        (self.skill/'history.jsonl').write_text('personal conversation')
        (self.skill/'leak.txt').write_text('ghp_'+('a1'*20))
        (self.skill/'scripts/escape').symlink_to(outside/'SKILL.md')
        plugin=self.home/'.codex/plugins/cache/market/family/2.0.0';(plugin/'skills/example').mkdir(parents=True)
        (plugin/'skills/example/SKILL.md').write_text('---\nname: example\ndescription: Different version\n---\n')
        (plugin/'scripts').mkdir();(plugin/'scripts/run.sh').write_text('echo run')
        (plugin/'LICENSE').write_text('Plugin license')
        (plugin/'tests/fixture').mkdir(parents=True);(plugin/'tests/fixture/SKILL.md').write_text('fixture')
        (plugin/'hooks').mkdir();(plugin/'hooks/run.sh').write_text('no registration')
    def tearDown(self):self.tmp.cleanup()
    def cmd(self,*args,ok=True):
        result=subprocess.run([sys.executable,str(SCRIPT),*args],text=True,capture_output=True)
        if ok:self.assertEqual(result.returncode,0,result.stderr)
        else:self.assertNotEqual(result.returncode,0,result.stdout)
        return result
    def export(self,apply=False):return self.cmd('export','--home',str(self.home),'--repo',str(self.repo),*(['--apply'] if apply else []))
    def test_dryrun_reproducibility_dedupe_variants_and_exclusions(self):
        self.export();self.assertFalse(self.repo.exists());self.export(True)
        inv=json.loads((self.repo/'inventory.json').read_text())
        self.assertEqual(inv['summary']['entries'],3)
        self.assertEqual(inv['summary']['unique_skill_payloads'],2)
        self.assertIn('example',inv['variants'])
        self.assertEqual(len(inv['exact_duplicates']),1)
        reasons=(self.repo/'exclusions.json').read_text()
        for word in ['broken symlink','outside approved','credential-shaped','file symlink','dependency/build/test']:self.assertIn(word,reasons)
        for paths in inv['bundle_files'].values():
            self.assertFalse(any(x.endswith('.env') or x.endswith('auth.json') or x.endswith('history.jsonl') or x.endswith('leak.txt') for x in paths))
        before={p.relative_to(self.repo).as_posix():p.read_bytes() for p in self.repo.rglob('*') if p.is_file()}
        self.export(True)
        after={p.relative_to(self.repo).as_posix():p.read_bytes() for p in self.repo.rglob('*') if p.is_file()}
        self.assertEqual(before,after)
        preview=json.loads(self.export().stdout);self.assertEqual(preview['changed_outputs'],0)
        self.cmd('verify','--repo',str(self.repo))
    def test_install_all_tools_idempotent_and_conflicts(self):
        self.export(True);inv=json.loads((self.repo/'inventory.json').read_text())
        entry=next(e for e in inv['entries'] if e['kind']=='local-or-shared' and e['tool']=='codex')
        for tool in ['codex','cursor','claude']:
            dest=self.root/tool/'skills';store=self.root/tool/'store'
            args=['install','--repo',str(self.repo),'--home',str(self.home),'--tool',tool,'--id',entry['id'],'--dest',str(dest),'--store',str(store)]
            self.cmd(*args);self.assertFalse(dest.exists())
            self.cmd(*args,'--apply');self.assertEqual((dest/'example/SKILL.md').read_text(),(self.skill/'SKILL.md').read_text())
            self.cmd(*args,'--apply');self.assertTrue((dest/'example').is_symlink())
        variant=next(e for e in inv['entries'] if e['kind']=='plugin-cache')
        self.cmd('install','--repo',str(self.repo),'--home',str(self.home),'--tool','codex','--id',entry['id'],'--id',variant['id'],ok=False)
        unmanaged=self.root/'unmanaged';(unmanaged/'example').mkdir(parents=True)
        self.cmd('install','--repo',str(self.repo),'--home',str(self.home),'--tool','codex','--id',entry['id'],'--dest',str(unmanaged),'--store',str(self.root/'other-store'),'--apply',ok=False)
        self.assertTrue((unmanaged/'example').is_dir())
    def test_source_protection_and_tampering(self):
        self.cmd('export','--repo',str(self.home/'.codex/skills'),'--home',str(self.home),'--apply',ok=False)
        self.export(True);inv=json.loads((self.repo/'inventory.json').read_text());e=inv['entries'][0]
        self.cmd('install','--repo',str(self.repo),'--home',str(self.home),'--tool','codex','--id',e['id'],'--dest',str(self.skill/'nested'),'--store',str(self.root/'store'),'--apply',ok=False)
        bundle=self.repo/'bundles'/e['bundle'];(bundle/e['skill_rel']/'SKILL.md').write_text('tampered')
        self.cmd('verify','--repo',str(self.repo),ok=False)
        self.cmd('install','--repo',str(self.repo),'--home',str(self.home),'--tool','codex','--id',e['id'],'--dest',str(self.root/'dest'),'--store',str(self.root/'store'),'--apply',ok=False)
    def test_sync_refreshes_local_bytes_preserves_prior_bundle(self):
        self.export(True);before=json.loads((self.repo/'inventory.json').read_text())
        old=next(e for e in before['entries'] if e['tool']=='codex' and e['kind']=='local-or-shared')
        (self.skill/'scripts/check.py').write_text('print("new local version")\n')
        self.export(True);after=json.loads((self.repo/'inventory.json').read_text())
        new=next(e for e in after['entries'] if e['id']==old['id'])
        self.assertNotEqual(old['bundle'],new['bundle']);self.assertTrue((self.repo/'bundles'/old['bundle']).exists())
        self.assertEqual(json.loads(self.export().stdout)['changed_outputs'],0)
    def test_shared_variant_registration_is_exported_and_source_protected(self):
        variants=self.home/'.agents/skill-variants';variants.mkdir()
        physical=variants/'custom-version';physical.mkdir()
        (physical/'SKILL.md').write_text('---\nname: example\n---\nLocal variant')
        (variants/'same-content-alias').symlink_to(self.skill)
        self.export(True);inv=json.loads((self.repo/'inventory.json').read_text())
        found=[e for e in inv['entries'] if e['kind']=='shared-variant']
        self.assertEqual(len(found),2)
        self.assertEqual(len({e['skill_digest'] for e in found}),2)
        e=found[0]
        self.cmd('install','--repo',str(self.repo),'--home',str(self.home),'--tool','codex','--id',e['id'],'--dest',str(physical/'nested'),'--store',str(self.root/'store'),'--apply',ok=False)
    def test_marketplace_packages_boundaries_notices_and_escape(self):
        for tool in ['cursor','claude','codex']:
            rel={'cursor':'.cursor/plugins/marketplaces/github.com/vendor/repo/revision',
                 'claude':'.claude/plugins/marketplaces/vendor',
                 'codex':'.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime'}[tool]
            checkout=self.home/rel;manifest=checkout/'.claude-plugin/marketplace.json'
            manifest.parent.mkdir(parents=True)
            package=checkout/'plugins/product';(package/'skills/design').mkdir(parents=True)
            (package/'skills/design/SKILL.md').write_text('---\nname: design\n---\nRead ../../scripts/run.py')
            (package/'scripts').mkdir();(package/'scripts/run.py').write_text('print("support")')
            (checkout/'LICENSE').write_text('Ancestor license')
            (checkout/'unregistered').mkdir();(checkout/'unregistered/SKILL.md').write_text('Do not discover')
            (package/'hooks').mkdir();(package/'hooks/settings.json').write_text('Do not copy')
            (package/'skills/escape').symlink_to(self.root/'private',target_is_directory=True)
            manifest.write_text(json.dumps({'plugins':[{'name':'product','source':'./plugins/product'},
              {'name':'escape','source':'./../../../../'}, {'name':'remote','source':{'source':'url','url':'https://github.com/example/remote'}}]}))
        self.export(True);inv=json.loads((self.repo/'inventory.json').read_text())
        found=[e for e in inv['entries'] if e['kind']=='marketplace-checkout']
        self.assertEqual({e['tool'] for e in found},{'cursor','claude','codex'})
        self.assertEqual(len(found),3)
        runtime=self.home/'.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime'
        self.cmd('export','--home',str(self.home),'--repo',str(runtime/'export'),'--apply',ok=False)
        self.cmd('install','--repo',str(self.repo),'--home',str(self.home),'--tool','codex','--id',found[0]['id'],'--dest',str(runtime/'nested'),'--store',str(self.root/'store'),'--apply',ok=False)
        for e in found:
            paths=inv['bundle_files'][e['bundle']]
            self.assertIn('scripts/run.py',paths)
            self.assertTrue(any(n.endswith('/LICENSE') for n in paths))
            self.assertFalse(any('hooks' in n or 'escape' in n for n in paths))
        for e in found:
            dest=self.root/('market-install-'+e['tool'])/'skills'
            store=self.root/('market-install-'+e['tool'])/'store'
            args=['install','--repo',str(self.repo),'--home',str(self.home),'--tool',e['tool'],
                  '--id',e['id'],'--dest',str(dest),'--store',str(store),'--apply']
            self.cmd(*args);self.cmd(*args)
            self.assertEqual((dest/'design/../../scripts/run.py').read_text(),'print("support")')
        self.assertEqual(json.loads(self.export().stdout)['changed_outputs'],0)
        self.cmd('verify','--repo',str(self.repo))

    def test_marketplace_root_plugin_and_symlink_checkout(self):
        checkout=self.home/'.cursor/plugins/marketplaces/root'
        (checkout/'.cursor-plugin').mkdir(parents=True)
        (checkout/'.cursor-plugin/marketplace.json').write_text(json.dumps({'plugins':[{'name':'root','source':'./'}]}))
        (checkout/'skills/root').mkdir(parents=True)
        (checkout/'skills/root/SKILL.md').write_text('---\nname: root\n---\nRoot package')
        (checkout/'skills/escape').symlink_to(self.root/'private',target_is_directory=True)
        alias=checkout.parent/'linked';alias.symlink_to(checkout,target_is_directory=True)
        self.export(True);inv=json.loads((self.repo/'inventory.json').read_text())
        found=[e for e in inv['entries'] if e['kind']=='marketplace-checkout']
        self.assertEqual(len(found),1)
        self.assertEqual(found[0]['skill_rel'],'skills/root')
        self.assertEqual(found[0]['package_source'],'~/.cursor/plugins/marketplaces/root')

    def test_retirement_and_empty_export_guard(self):
        self.export(True)
        import shutil
        shutil.rmtree(self.skill)
        result=self.export();self.assertTrue(json.loads(result.stdout)['removed_entries'])
        self.cmd('export','--home',str(self.home),'--repo',str(self.repo),'--apply',ok=False)
        self.cmd('export','--home',str(self.home),'--repo',str(self.repo),'--apply','--allow-retire')
        empty=self.root/'empty-home';empty.mkdir()
        self.cmd('export','--home',str(empty),'--repo',str(self.root/'empty-export'),'--apply',ok=False)
    def test_internal_resource_links_and_new_secrets(self):
        linked=self.skill/'scripts/alias.py';linked.symlink_to(self.skill/'scripts/check.py')
        self.export(True);inv=json.loads((self.repo/'inventory.json').read_text())
        e=next(e for e in inv['entries'] if e['tool']=='codex' and e['kind']=='local-or-shared')
        self.assertTrue((self.repo/'bundles'/e['bundle']/'scripts/alias.py').is_file())
        self.assertFalse((self.repo/'bundles'/e['bundle']/'scripts/alias.py').is_symlink())
        data=b'innocent example source'
        module.REVIEWED_EXAMPLES[module.sha(data)]='test reviewed example'
        self.assertIsNone(module.secret_reason(data))
        self.assertTrue(module.secret_reason(data+b' ghp_'+b'a1'*20))
    def test_secret_detection_and_placeholders(self):
        for sample in ['ghp_'+('a1'*20),'-----BEGIN PRIVATE KEY-----', 'password="rV8kZ6cM4aS2bD9hJ7eF5qW3"', 'https://alice:password@host/path']:
            self.assertTrue(module.secret_reason(sample.encode()),sample)
        self.assertIsNone(module.secret_reason(b'api_key="your_example_key_123456789"'))
    def test_unsafe_paths_and_links(self):
        self.export(True);p=self.repo/'inventory.json';inv=json.loads(p.read_text())
        inv['entries'][0]['skill_rel']='../../private';p.write_text(json.dumps(inv))
        self.cmd('verify','--repo',str(self.repo),ok=False)
        linked=self.root/'linked';linked.symlink_to(self.home/'.codex')
        self.cmd('export','--repo',str(linked/'export'),'--home',str(self.home),'--apply',ok=False)

if __name__=='__main__':unittest.main()
