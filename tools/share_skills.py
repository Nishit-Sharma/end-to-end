#!/usr/bin/env python3
"""Make the verified archive available through shared skills; preview by default."""
import argparse
import collections
import json
import os
from pathlib import Path
import re
import shutil
import skills


def source_path(entry, home):
    source=entry['source']
    if not source.startswith('~/') or '..' in Path(source[2:]).parts:return None
    return home/source[2:]


def plan(inv, home):
    entries=inv['entries'];groups=collections.defaultdict(list)
    for e in entries:groups[e['name']].append(e)
    packages=skills.marketplace_packages(home)
    canonical={};covered=set();claude=set()
    for e in entries:
        p=source_path(e,home)
        if p is None or not (p/'SKILL.md').is_file():continue
        if e['tool']=='shared':covered.add(e['skill_digest'])
        if e['tool']=='shared' and e['kind']=='local-or-shared' and skills.under(p,home/'.agents/skills') and skills.link_allowed(p.resolve(),home,packages):canonical.setdefault(e['name'],p)
        if e['tool']=='claude' and e['kind']=='local-or-shared':claude.add(e['name'])
    store=home/'.local/share/personal-ai-skills'
    statepath=store/'installations.json'
    if skills.has_symlink(statepath):raise ValueError('Symlink in installation state path')
    state=json.loads(statepath.read_text()) if statepath.exists() else {'schema':skills.SCHEMA,'links':{}}
    if state.get('schema')!=skills.SCHEMA:raise ValueError('Unsupported installation state')
    actions=[];conflicts=[]
    kinds={'local-or-shared':0,'shared-variant':1,'plugin-cache':2,'plugin-mirror':3,'local-plugin':4,'marketplace-checkout':5,'builtin':6}
    def rank(e):
        source=source_path(e,home);root=skills.plugin_base(source.resolve(),home,packages) if source and source.exists() else None
        numeric=re.fullmatch(r'(?:release_v)?(\d+(?:\.\d+)+)',root.name) if root else None
        latest=root.parent/'latest' if root else None
        pinned=bool(latest and latest.is_symlink() and latest.resolve()==root)
        version=tuple(-int(x) for x in numeric[1].split('.')) if numeric else ()
        modified=-root.stat().st_mtime_ns if root and not numeric else 0
        return (kinds.get(e['kind'],9),{'codex':0,'cursor':1,'claude':2,'shared':3}[e['tool']],
                not pinned,not bool(numeric),version,modified,e['source'])
    def record(e,link,target,kind):
        if link.exists() or link.is_symlink():
            if link.is_symlink() and link.resolve()==target.resolve():return True
            conflicts.append({'path':skills.display(link,home),'reason':'existing local skill preserved'});return False
        actions.append({'entry':e['id'],'link':str(link),'target':str(target),'bundle':e['bundle'],'kind':kind})
        return True
    for name,group in sorted(groups.items()):
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*',name):continue
        if name.lower()=='synced' or name.lower().startswith('anthropic-skills'):continue
        if name not in canonical:
            e=min(group,key=rank);link=home/'.agents/skills'/name;target=store/'bundles'/e['bundle']/e['skill_rel']
            if record(e,link,target,'canonical'):
                canonical[name]=link;covered.add(e['skill_digest'])
    # Keep every distinct payload in the agents folder without activating conflicting names.
    by_digest=collections.defaultdict(list)
    for e in entries:by_digest[e['skill_digest']].append(e)
    for digest,group in sorted(by_digest.items()):
        if digest in covered:continue
        e=min(group,key=rank);slug=re.sub(r'[^A-Za-z0-9_-]+','-',e['name']).strip('-') or 'skill'
        link=home/'.agents/skill-variants'/(slug+'__archive__'+digest[:12]);target=store/'bundles'/e['bundle']/e['skill_rel']
        if record(e,link,target,'variant'):covered.add(digest)
    # Codex and Cursor read ~/.agents/skills; Claude Code needs its own discovery aliases.
    for name,target in sorted(canonical.items()):
        if name in claude or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*',name):continue
        e=min(groups[name],key=rank);record(e,home/'.claude/skills'/name,target,'claude-alias')
    return actions,conflicts,state


def run(args):
    repo=Path(args.repo).resolve();home=Path(args.home).expanduser().resolve()
    inv=skills.verify(repo);actions,conflicts,state=plan(inv,home)
    report={'mode':'apply' if args.apply else 'dry-run','changes_by_kind':dict(collections.Counter(a['kind'] for a in actions)),
            'preserved_conflicts':conflicts,'plan':actions,
            'names_requiring_adaptation':sorted({e['name'] for e in inv['entries'] if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*',e['name'])})}
    if args.report:skills.write(Path(args.report),skills.dump(report))
    print(skills.dump({k:v for k,v in report.items() if k!='plan'}))
    if not args.apply:return
    store=home/'.local/share/personal-ai-skills'
    for base in [home/'.agents/skills',home/'.agents/skill-variants',home/'.claude/skills',store,store/'bundles']:
        if skills.has_symlink(base):raise ValueError('Symlink in destination path')
        if skills.under(base.resolve(),repo) or skills.under(repo,base.resolve()):raise ValueError('Destination overlaps archive')
    if store.exists() and any(store.iterdir()) and not (store/'installations.json').exists():raise ValueError('Unmanaged bundle store')
    copied=set()
    for action in actions:
        if action['kind']=='claude-alias':continue
        digest=action['bundle'];bundle=store/'bundles'/digest
        if digest in copied:continue
        if skills.has_symlink(bundle):raise ValueError('Symlink in bundle store')
        if bundle.exists():
            files={}
            for d,ds,fs in os.walk(bundle,followlinks=False):
                if any((Path(d)/n).is_symlink() for n in ds+fs):raise ValueError('Symlink in stored bundle')
                for n in fs:
                    p=Path(d)/n;files[p.relative_to(bundle).as_posix()]={'sha256':skills.sha(p.read_bytes()),'executable':bool(p.stat().st_mode&0o100)}
            if files!=inv['bundle_files'][digest]:raise ValueError('Modified stored bundle; preserve local edits')
        else:
            bundle.parent.mkdir(parents=True,exist_ok=True);shutil.copytree(repo/'bundles'/digest,bundle)
        copied.add(digest)
    for action in actions:
        link=Path(action['link']);target=Path(action['target'])
        if link.exists() or link.is_symlink():raise ValueError('Destination changed after preview')
        if not (target/'SKILL.md').is_file():raise ValueError('Missing target instructions')
        link.parent.mkdir(parents=True,exist_ok=True);link.symlink_to(target,target_is_directory=True)
        state['links'][str(link)]={k:action[k] for k in ['entry','target','bundle']}
    if actions:skills.write(store/'installations.json',skills.dump(state))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',default=str(skills.REPO));p.add_argument('--home',default=str(Path.home()))
    p.add_argument('--apply',action='store_true');p.add_argument('--report')
    try:run(p.parse_args())
    except (OSError,ValueError,KeyError) as e:p.exit(1,str(e)+'\n')
