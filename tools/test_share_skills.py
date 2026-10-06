import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS=Path(__file__).parent

class ShareTests(unittest.TestCase):
    def run_tool(self,name,*args,ok=True):
        r=subprocess.run([sys.executable,str(TOOLS/name),*args],capture_output=True,text=True)
        self.assertEqual(r.returncode==0,ok,r.stdout+r.stderr)
        return r
    def test_complete_sharing_variants_support_and_repeat_export(self):
        with tempfile.TemporaryDirectory() as t:
            base=Path(t);home=base/'home';repo=base/'repo'
            for tool,body in [('codex','first'),('cursor','second')]:
                p=home/f'.{tool}/plugins/cache/vendor/pkg/1.0.0'
                (p/'skills/example').mkdir(parents=True)
                (p/'skills/example/SKILL.md').write_text('---\nname: example\n---\n'+body)
                (p/'scripts').mkdir();(p/'scripts/run.py').write_text('print("support")')
            args=['--home',str(home),'--repo',str(repo)]
            self.run_tool('skills.py','export',*args,'--apply')
            self.run_tool('share_skills.py',*args)
            self.assertFalse((home/'.agents').exists())
            self.run_tool('share_skills.py',*args,'--apply')
            self.assertTrue((home/'.agents/skills/example/SKILL.md').is_file())
            self.assertTrue((home/'.claude/skills/example/SKILL.md').is_file())
            self.assertEqual(len(list((home/'.agents/skill-variants').iterdir())),1)
            self.assertEqual((home/'.agents/skills/example/../../scripts/run.py').read_text(),'print("support")')
            r=self.run_tool('share_skills.py',*args,'--apply')
            self.assertIn('"changes_by_kind": {}',r.stdout)
            self.run_tool('skills.py','export',*args,'--apply')
            inv=json.loads((repo/'inventory.json').read_text())
            self.assertEqual(len({e['skill_digest'] for e in inv['entries'] if e['tool']=='shared'}),2)
            shared=next(e for e in inv['entries'] if e['tool']=='shared' and e['kind']=='local-or-shared')
            self.assertIn('scripts/run.py',inv['bundle_files'][shared['bundle']])
            self.assertEqual(json.loads(self.run_tool('skills.py','export',*args).stdout)['changed_outputs'],0)
            self.run_tool('skills.py','verify','--repo',str(repo))
    def test_preserves_existing_shared_and_claude_skills(self):
        with tempfile.TemporaryDirectory() as t:
            base=Path(t);home=base/'home';repo=base/'repo'
            for rel,body in [('.codex/skills/example','archive'),('.agents/skills/example','shared-local'),('.claude/skills/example','claude-local')]:
                p=home/rel;p.mkdir(parents=True);(p/'SKILL.md').write_text('---\nname: example\n---\n'+body)
            args=['--home',str(home),'--repo',str(repo)]
            self.run_tool('skills.py','export',*args,'--apply');self.run_tool('share_skills.py',*args,'--apply')
            self.assertTrue((home/'.agents/skills/example/SKILL.md').read_text().endswith('shared-local'))
            self.assertTrue((home/'.claude/skills/example/SKILL.md').read_text().endswith('claude-local'))
            self.assertEqual(len(list((home/'.agents/skill-variants').iterdir())),2)

if __name__=='__main__':unittest.main()
