#!/usr/bin/env python3
"""Archive installed skills without executing them. Preview unless --apply is set."""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile

SCHEMA = 1
REPO = Path(__file__).resolve().parents[1]
ROOTS = {'codex': ['.codex/skills'], 'cursor': ['.cursor/skills', '.cursor/skills-cursor'],
         'claude': ['.claude/skills'], 'shared': ['.agents/skills', '.agents/skill-variants']}
SAFE_LINK_ROOTS = ['.codex/skills', '.cursor/skills', '.cursor/skills-cursor', '.claude/skills',
 '.agents/skills', '.agents/skill-variants', '.codex/plugins/cache', '.cursor/plugins/cache', '.claude/plugins/cache',
 '.codex/.tmp/plugins/plugins', '.codex/.tmp/bundled-marketplaces/openai-bundled/plugins',
 '.codex/vendor_imports/skills']
MARKETPLACE_ROOTS = {'cursor': ['.cursor/plugins/marketplaces'],
 'claude': ['.claude/plugins/marketplaces'],
 'codex': ['.codex/.tmp/marketplaces', '.codex/.tmp/plugins',
           '.codex/.tmp/bundled-marketplaces',
           '.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime']}


def marketplace_packages(home):
    """Admit physical local packages explicitly registered by marketplace manifests."""
    packages=[];seen=set()
    for tool, roots in MARKETPLACE_ROOTS.items():
        for rel in roots:
            base=home/rel
            if not base.is_dir() or has_symlink(base):continue
            for d,ds,fs in os.walk(base,followlinks=False):
                ds[:]=sorted(n for n in ds if n not in PRUNE and not n.startswith('.') and
                             n not in {'_staging','staging'} and not (Path(d)/n).is_symlink())
                checkout=Path(d)
                for manifest_rel in ['.claude-plugin/marketplace.json','.cursor-plugin/marketplace.json','.agents/plugins/marketplace.json']:
                    manifest=checkout/manifest_rel
                    if not manifest.is_file() or has_symlink(manifest):continue
                    try:data=json.loads(manifest.read_text())
                    except (ValueError,OSError):continue
                    for item in data.get('plugins',[]):
                        source=item.get('source')
                        if isinstance(source,dict):
                            source=source.get('path') if source.get('source')=='local' else None
                        if not isinstance(source,str) or not source.startswith('./'):continue
                        raw=checkout/source
                        if '..' in Path(source).parts or has_symlink(raw):continue
                        package=raw.resolve()
                        if not under(package,checkout) or not package.is_dir():continue
                        key=(tool,package)
                        if key in seen:continue
                        seen.add(key);packages.append((tool,package,checkout))
    # Cursor also supports physical local plugin packages, separate from its cache.
    local=home/'.cursor/plugins/local'
    if local.is_dir() and not has_symlink(local):
        for package in sorted(local.iterdir()):
            if package.is_dir() and not has_symlink(package) and any(
                (package/rel).is_file() and not has_symlink(package/rel)
                for rel in ['plugin.json','.cursor-plugin/plugin.json','.claude-plugin/plugin.json']):
                packages.append(('cursor',package,package))
    return packages


# The shared catalog explicitly registers these extension skills. Do not crawl extensions.
EXTENSION_SKILL_PATHS = ['.github/skills/', '/src/lm/skills/', '/out/skills/']
PRUNE = {'.git', 'node_modules', '.venv', 'venv', '__pycache__', '.pytest_cache', '.mypy_cache',
 '.next', '.cache', '.gbrain', '.slate', '.hermes', '.kiro', '.factory', '.opencode',
 '.openclaw', '.gstack', 'sessions', 'memories', 'rollout_summaries', 'logs', 'history',
 'test', 'tests', 'fixtures', '__fixtures__', 'examples-private', 'dist', 'build', 'coverage', '.trash'}
DENY_NAMES = {'.git', '.gitconfig', '.git-credentials', '.DS_Store', 'auth.json', 'credentials.json', 'credentials', 'cookies.json',
 'cookies.sqlite', 'mcp.json', '.mcp.json', 'settings.json', 'config.toml',
 'memory_summary.md', 'MEMORY.md', 'history.jsonl', '.npmrc', '.netrc', '.pypirc',
 'id_rsa', 'id_ed25519', '.sync-manifest.json'}
NOTICE = re.compile(r'^(license|licence|notice|copying|copyright)(\..*)?$', re.I)
SUPPORT_DIRS = {'scripts', 'references', 'assets', 'resources', 'lib', 'src', 'bin', 'templates', 'sdk'}
SUPPORT_FILES = {'README.md', 'package.json', 'package-lock.json', 'pnpm-lock.yaml', 'bun.lock',
 'bun.lockb', 'requirements.txt', 'pyproject.toml', 'uv.lock', 'VERSION', 'setup', 'tsconfig.json'}
TOKEN_PATTERNS = [re.compile(x) for x in [
 r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
 r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b',
 r'\b(?:sk-(?:proj-|ant-api\d*-)?[A-Za-z0-9_-]{32,}|xox[baprs]-[A-Za-z0-9-]{20,})\b',
 r'\bAKIA[0-9A-Z]{16}\b',
 r'\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\b',
 r'https?://[^\s/:]+:[^\s/@]+@[^\s]+']]
ASSIGNMENT = re.compile(r'''(?im)["']?(?:api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret|password|secret[_-]?key)["']?\s*[:=]\s*["']([^\s"'<>]{16,})["']''')
PLACEHOLDER = re.compile(r'example|placeholder|your[_-]|replace|changeme|dummy|test|fake|\.\.\.|\$|process\.|os\.|getenv|environ|insert|token_here|xxxx|12345', re.I)


def dump(obj):
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + '\n'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def under(path, root):
    return path == root or root in path.parents


def display(path, home):
    try: return '~/' + path.relative_to(home).as_posix()
    except ValueError: return '<outside-home>/' + path.name


# Reviewed examples are exact content hashes, never path-only exemptions.
# These five upstream files contain documentation examples or redaction test patterns.
REVIEWED_EXAMPLES = {'2f8f7314ad5ec78e436655b9c294ec2215ed7bd2780b5f5a82d9375f2b705e7b': '.agents/skills/gstack/lib/redact-patterns.ts', '70c1d1ccf3518dfcd2e75c318003c1b2a8ea4b541974443fe38f01c78da6da2b': '.agents/skills/gstack/scripts/resolvers/redact-doc.ts', 'e728d5002153125bccb2c254e632f63cd4f1431dae080ff2d72570a4fa4d7ae4': '.codex/.tmp/plugins/plugins/base44/skills/base44-sdk/references/auth.md', '82147ea632fe53d3fb674d374dd88ed117b0c978db96341bbdba70013d2b4999': '.codex/.tmp/plugins/plugins/twilio-developer-kit/skills/twilio-webhook-architecture/SKILL.md', '5ef6f6a95ed6650f38bdf6e5925930e9dab8f3164d223469aa2a00036b2f0377': '.cursor/plugins/cache/cursor-public/compound-engineering/dd1bf2b8d905fb9283ca16459bcc4ed172afa8fd/skills/ce-polish/scripts/live-endpoint.js'}


def secret_reason(data):
    if sha(data) in REVIEWED_EXAMPLES:return None
    # Scan binary bytes too for high confidence token/private-key signatures.
    text = data.decode('utf-8', errors='replace')
    for pattern in TOKEN_PATTERNS:
        for m in pattern.finditer(text):
            if not PLACEHOLDER.search(m.group()): return 'credential-shaped content'
    for m in ASSIGNMENT.finditer(text):
        if not PLACEHOLDER.search(m[1]) and re.search(r'[A-Za-z]',m[1]) and re.search(r'[0-9]',m[1]):
            return 'literal secret-like assignment'
    return None


def unsafe_name(path):
    name = path.name
    if name in DENY_NAMES: return 'auth/config/state or unrelated file'
    if name.startswith('.env') and name not in {'.env.example', '.env.sample', '.env.template'}:
        return 'environment secrets file'
    if path.suffix.lower() in {'.sqlite', '.sqlite3', '.db', '.pem', '.key', '.p12', '.pfx', '.pyc'}:
        return 'credential/database/runtime file'
    if re.search(r'(chat[-_]?history|conversation[-_]?history|responses\.json|session[-_]?index)',name,re.I):
        return 'chat/history fixture or state'
    return None


def link_allowed(path, home, packages=None):
    if any(under(path, home/x) for x in SAFE_LINK_ROOTS): return True
    if any(under(path,package) for _,package,_ in (marketplace_packages(home) if packages is None else packages)):return True
    store=home/'.local/share/personal-ai-skills'
    statefile=store/'installations.json'
    if under(path,store/'bundles') and statefile.is_file() and not has_symlink(statefile):
        state=json.loads(statefile.read_text())
        if state.get('schema')==SCHEMA and any(under(path,Path(v['target'])) for v in state.get('links',{}).values()):return True
    ext = home/'.cursor/extensions'
    return under(path,ext) and any(x in path.as_posix()+'/' for x in EXTENSION_SKILL_PATHS)


def metadata(skill):
    text = skill.read_text(errors='replace')
    front = text.split('---', 2)[1] if text.startswith('---') and text.count('---')>=2 else ''
    def field(key):
        m = re.search(r'^'+re.escape(key)+r':\s*(.*)$', front, re.M)
        if not m: return ''
        value=m[1].strip()
        if value in {'|','>','|-','>-'}:
            value=' '.join(re.findall(r'^\s{2,}(.*)$',front[m.end():],re.M))
        return value.strip('"\'')
    name=field('name') or skill.parent.name
    return {'name':name,'description':field('description'),
            'explicit_only':field('disable-model-invocation').lower()=='true' or bool(re.search('only when explicitly invoked|use only when explicitly',text,re.I)),
            'host_paths':bool(re.search(r'/Users/[^/\s]+/',text)),
            'plugin_tools':bool(re.search(r'(mcp__|app://|connector|artifact_session|tools\.)',text))}


def plugin_base(path, home, packages=None):
    for tool in ['codex','cursor','claude']:
        cache=home/f'.{tool}/plugins/cache'
        if under(path,cache):
            rel=path.relative_to(cache).parts
            if len(rel)>=3:return cache/Path(*rel[:3])
    for rel in ['.codex/.tmp/plugins/plugins','.codex/.tmp/bundled-marketplaces/openai-bundled/plugins']:
        root=home/rel
        if under(path,root) and len(path.relative_to(root).parts)>=1:
            return root/path.relative_to(root).parts[0]
    store=home/'.local/share/personal-ai-skills'
    if under(path,store/'bundles') and link_allowed(path,home,packages):
        relative=path.relative_to(store/'bundles').parts
        if relative and re.fullmatch(r'[0-9a-f]{64}',relative[0]):return store/'bundles'/relative[0]
    matches=[package for _,package,_ in (marketplace_packages(home) if packages is None else packages) if under(path,package)]
    return max(matches,key=lambda p:len(p.parts)) if matches else None


def discover(home):
    entries=[];excluded=[]; seen=set();packages=marketplace_packages(home)
    def exclude(p,reason):excluded.append({'source':display(p,home),'reason':reason})
    def scan(base,tool,kind,boundary=None):
        if not base.exists():
            if base.is_symlink():exclude(base,'broken symlink')
            return
        actual=base.resolve()
        if under(actual,home) and any(part in {'tests','test','fixtures','__fixtures__'} for part in actual.relative_to(home).parts):
            exclude(base,'test/fixture skill registration');return
        if not link_allowed(actual,home,packages):
            exclude(base,'resolved path outside approved skill/plugin roots');return
        if base.is_symlink() and not link_allowed(actual,home,packages):
            exclude(base,'symlink outside approved skill/plugin roots');return
        boundary=boundary or actual
        for d,ds,fs in os.walk(actual,followlinks=False):
            dp=Path(d)
            keep=[]
            for n in sorted(ds):
                child=dp/n
                if n in PRUNE:
                    if n in {'test','tests','fixtures','__fixtures__'}:exclude(base/child.relative_to(actual),'test/fixture tree excluded from skill discovery')
                    continue
                if child.is_symlink():
                    # Only registered top-level skill aliases are followed by callers.
                    exclude(base/child.relative_to(actual),'nested symlink not followed');continue
                keep.append(n)
            ds[:]=keep
            if 'SKILL.md' not in fs:continue
            skill=dp/'SKILL.md'
            source=base/dp.relative_to(actual)
            if skill.is_symlink():
                if not skill.exists() or not link_allowed(skill.resolve(),home,packages):
                    exclude(source,'symlinked SKILL.md outside approved skill roots');continue
                dp=skill.resolve().parent;skill=skill.resolve()
            key=(tool,display(source,home))
            if key in seen:continue
            seen.add(key)
            root=plugin_base(dp,home,packages)
            gstack=home/'.agents/skills/gstack'
            if under(dp,gstack):root=gstack
            root=root or dp
            entries.append(dict(id=tool+'-'+sha(key[1].encode())[:12],tool=tool,kind=kind,
                source=display(source,home),resolved_source=display(dp,home),
                _skill=dp,_root=root,skill_rel=dp.relative_to(root).as_posix(),**metadata(skill)))
    for tool,rels in ROOTS.items():
        for rel in rels:
            base=home/rel
            if not base.is_dir():continue
            for child in sorted(base.iterdir()):
                if child.is_dir() or child.is_symlink():scan(child,tool,'builtin' if rel.endswith('skills-cursor') or child.name=='.system' else 'shared-variant' if rel.endswith('skill-variants') else 'local-or-shared')
    for tool in ['codex','cursor','claude']:
        cache=home/f'.{tool}/plugins/cache'
        if not cache.is_dir():continue
        for market in sorted(cache.iterdir()):
            if market.is_symlink() or not market.is_dir():continue
            for family in sorted(market.iterdir()):
                if family.is_symlink() or not family.is_dir():continue
                for version in sorted(family.iterdir()):
                    if version.is_symlink():
                        exclude(version,'cache alias; physical revisions inventoried separately');continue
                    if version.is_dir():scan(version,tool,'plugin-cache')
    for tool,package,checkout in packages:
        scan(package,tool,'local-plugin' if under(package,home/'.cursor/plugins/local') else 'marketplace-checkout')
    # Shared plugin mirrors may expose skills that no cache scan could reach.
    mirror=home/'.agents/plugin-sources'
    if mirror.exists():
        for toolbase in sorted(mirror.iterdir()):
            if toolbase.name not in {'codex','cursor','claude'} or toolbase.is_symlink():continue
            for market in sorted(toolbase.iterdir()):
                if market.is_symlink() or not market.is_dir():continue
                for plugin in sorted(market.iterdir()):scan(plugin,toolbase.name,'plugin-mirror')
    return sorted(entries,key=lambda e:e['id']),excluded


def gather(root, home, excluded, registered_skills=(), packages=None):
    result={}
    plugin=plugin_base(root,home,packages)==root and not under(root,home/'.local/share/personal-ai-skills/bundles')
    gstack=root==home/'.agents/skills/gstack'
    def add_exclusion(p,reason):excluded.append({'source':display(p,home),'reason':reason})
    def visit(base, virtual=None, ancestry=()):
        virtual=virtual or base
        if base.resolve() in ancestry:
            add_exclusion(base,'symlink cycle');return
        ancestry=(*ancestry,base.resolve())
        for d,ds,fs in os.walk(base,followlinks=False):
            dp=Path(d);output_dir=virtual/dp.relative_to(base);keep=[]
            for n in sorted(ds):
                p=dp/n
                if n in PRUNE: add_exclusion(p,'dependency/build/test/state tree');continue
                if dp.name in {'.agents','.codex','.cursor','.claude'} and n!='skills':
                    add_exclusion(p,'host configuration outside skills');continue
                if p.is_symlink():
                    target=p.resolve()
                    if p.exists() and under(target,root) and not any(x in PRUNE for x in target.relative_to(root).parts):
                        visit(target,output_dir/n,ancestry)
                    else:add_exclusion(p,'nested directory symlink outside bundle boundary')
                    continue
                if plugin and dp==root and not (n in SUPPORT_DIRS or 'skills' in n or n in {'.agents','.codex','.cursor','.claude'}):
                    add_exclusion(p,'plugin sibling outside skill/support allowlist');continue
                if n.startswith('.') and n not in {'.codex-plugin','.cursor-plugin','.claude-plugin','.agents','.codex','.cursor','.claude'}:
                    add_exclusion(p,'hidden state/config directory');continue
                if n in {'.codex-plugin','.cursor-plugin','.claude-plugin'}:
                    # Keep plugin manifest as provenance, never register hooks/MCP.
                    keep.append(n);continue
                keep.append(n)
            ds[:]=keep
            for n in sorted(fs):
                p=dp/n;rel=(output_dir/n).relative_to(root).as_posix()
                if p.is_symlink():
                    if not p.exists() or not under(p.resolve(),root):
                        add_exclusion(p,'file symlink not followed');continue
                    p=p.resolve()
                reason=unsafe_name(Path(n)) or unsafe_name(p)
                if reason:add_exclusion(p,reason);continue
                if plugin and dp==root and n not in SUPPORT_FILES and not NOTICE.match(n):
                    add_exclusion(p,'plugin sibling outside skill/support allowlist');continue
                if dp.name in {'.codex-plugin','.cursor-plugin','.claude-plugin'} and n!='plugin.json':
                    add_exclusion(p,'plugin hooks/MCP/config not exported');continue
                if gstack and dp==root and n in {'AGENTS.md','CLAUDE.md','TODOS.md','conductor.json'}:
                    add_exclusion(p,'root assistant instructions or task state');continue
                if dp.name in {'.agents','.codex','.cursor','.claude'}:
                    add_exclusion(p,'host configuration outside skills');continue
                size=p.stat().st_size
                if size>25*1024*1024:add_exclusion(p,'oversized generated/binary file; rebuild locally');continue
                data=p.read_bytes()
                # Bundled executables are platform-specific; source and launch scripts remain.
                if data[:4] in {b'\x7fELF',b'\xcf\xfa\xed\xfe',b'\xfe\xed\xfa\xcf',b'\xca\xfe\xba\xbe'}:
                    add_exclusion(p,'compiled executable; rebuild locally');continue
                reason=secret_reason(data)
                if reason:add_exclusion(p,reason);continue
                result[rel]=(data, bool(p.stat().st_mode & stat.S_IXUSR))
    visit(root)
    # Some plugins register skills in directories such as automations/*/skills.
    # Copy only discovered skill subtrees, not surrounding schedules or actions.
    for skillroot in registered_skills:
        relative=skillroot.relative_to(root).as_posix()
        instruction=('' if relative=='.' else relative+'/')+'SKILL.md'
        if instruction not in result:visit(skillroot)
    # Keep ancestor notices beside standalone skills, even when their source tree is elsewhere.
    if not plugin and not gstack:
        for parent in [root,*root.parents]:
            if not under(parent,home) or parent==home:break
            for p in sorted(parent.iterdir()):
                if p.is_file() and not p.is_symlink() and NOTICE.match(p.name):
                    data=p.read_bytes()
                    if secret_reason(data):add_exclusion(p,'credential-shaped notice');continue
                    rel=p.name if parent==root else '_notices/'+sha(display(parent,home).encode())[:8]+'/'+p.name
                    result.setdefault(rel,(data,False))
            if parent.name in {'skills','.system'}:break
    # Package boundaries may be below the checkout's license and copyright notices.
    for _,package,checkout in (marketplace_packages(home) if packages is None else packages):
        if package!=root:continue
        for parent in root.parents:
            if not under(parent,checkout):break
            for notice in sorted(parent.iterdir()):
                if notice.is_file() and not notice.is_symlink() and NOTICE.match(notice.name):
                    data=notice.read_bytes()
                    if secret_reason(data):add_exclusion(notice,'credential-shaped notice');continue
                    result.setdefault('_notices/'+sha(display(parent,home).encode())[:8]+'/'+notice.name,(data,False))
    return result


def upstream(root):
    if not (root/'.git').exists():return None
    result=subprocess.run(['git','-C',str(root),'config','--local','--get','remote.origin.url'],capture_output=True,text=True)
    url=result.stdout.strip()
    # Export only a repository locator, never userinfo, query strings, or arbitrary local remotes.
    m=re.fullmatch(r'(?:https://github\.com/|git@github\.com:)([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?',url)
    return 'https://github.com/'+m[1] if m else None


def tree_hash(files):
    return sha(dump({k:{'sha256':sha(v[0]),'executable':v[1]} for k,v in sorted(files.items())}).encode())


def has_symlink(path):
    # macOS aliases /tmp and /var are system paths, not user-controlled installation links.
    return any(p.is_symlink() and str(p) not in {'/tmp','/var'} for p in [path,*path.parents])


def safe_repo(repo, home):
    if has_symlink(repo):raise ValueError('Export destination has a symlink component')
    repo=repo.resolve()
    for rel in ['.codex','.cursor','.claude','.agents',
                '.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime']:
        src=(home/rel).resolve()
        if under(repo,src) or under(src,repo):raise ValueError('Export destination overlaps a source installation')
    return repo


def write(path,data):
    if has_symlink(path):raise ValueError('Refusing output symlink')
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(data)


def render_catalog(inventory):
    lines=['# Skill catalog','', 'Every row records a local installation or alias. Identical skill content shares a digest. Distinct versions stay separate. Click Usage for the invocation, source, dependencies, and full instructions.','',
           '| Tool | Skill | Kind | Usage |','| --- | --- | --- | --- |']
    for e in inventory['entries']:
        lines.append(f"| {e['tool']} | {e['name'].replace('|','/')} | {e['kind']} | [Usage](usage/{e['id']}.md) |")
    return '\n'.join(lines)+'\n'


def render_usage(e):
    skillpath=f"../../bundles/{e['bundle']}/{e['skill_rel']}/SKILL.md".replace('/./','/')
    notes=[]
    if e['host_paths']:notes.append('The original skill contains Mac-specific paths. Review and adapt those paths on the new computer before invocation. The archive preserves its original instructions.')
    if e['plugin_tools']:notes.append('This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.')
    if e['kind']=='marketplace-checkout':notes.append('This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.')
    if e['kind']=='builtin':notes.append('This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.')
    if not e['notices']:notes.append('No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.')
    return (f"""# {e['name']}

{e['description'] or 'No description in the installed frontmatter. Read the original instructions before using this skill.'}

Read the [complete installed instructions]({skillpath}) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use ${e['name']} for <your task and constraints>.`
- Cursor or Claude Code: `/{e['name']} <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: {'yes' if e['explicit_only'] else 'follow the skill instructions and host policy'}.
- Source: `{e['source']}`.
- Resolved source: `{e['resolved_source']}`.
- Package source: `{e['package_source']}`.
- Upstream repository: {e['upstream'] or 'not recorded locally'}.
- Stable archive entry: `{e['id']}`.
- Skill content SHA-256: `{e['skill_digest']}`.
- Support bundle: `{e['bundle']}`.
- Notices: {', '.join('`'+n+'`' for n in e['notices']) or 'none found'}.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id {e['id']}
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

"""+'\n\n'.join(notes)).rstrip()+'\n'


def configurations(home):
    result={}
    p=home/'.codex/config.toml'
    if p.exists():
        text=p.read_text();result['codex_plugins']=[{'name':m[1],'enabled':m[2]=='true'} for m in re.finditer(r'\[plugins\."([^"\n]+)"\]\s*enabled\s*=\s*(true|false)',text)]
    p=home/'.claude/plugins/installed_plugins.json'
    if p.exists():
        d=json.loads(p.read_text());result['claude_plugins']=[{'name':k,'versions':sorted({v.get('version','unknown') for v in vs})} for k,vs in d.get('plugins',{}).items()]
    p=home/'.agents/.skill-lock.json'
    if p.exists():
        d=json.loads(p.read_text());result['shared_lock_sources']={k:{x:v[x] for x in ['source','sourceType','sourceUrl','skillPath','pluginName'] if x in v and not secret_reason(str(v[x]).encode())} for k,v in d.get('skills',{}).items()}
    return result


def export(args):
    home=Path(args.home).expanduser().resolve();repo=safe_repo(Path(args.repo),home)
    if has_symlink(repo/'bundles'):raise ValueError('Export bundle directory has a symlink component')
    entries,excluded=discover(home);packages=marketplace_packages(home);bundles={};byroot={};valid=[]
    registered=collections.defaultdict(set)
    for e in entries:registered[e['_root']].add(e['_skill'])
    for e in entries:
        root=e.pop('_root');skill=e.pop('_skill')
        if root not in byroot:
            data=gather(root,home,excluded,sorted(registered[root]),packages);digest=tree_hash(data)
            byroot[root]=(digest,data);bundles[digest]=data
        digest,data=byroot[root];rel=e['skill_rel'];prefix='' if rel=='.' else rel+'/'
        if prefix+'SKILL.md' not in data:
            excluded.append({'source':e['source'],'reason':'skill instructions outside exported tree or rejected by safety policy'});continue
        skillfiles={k[len(prefix):]:v for k,v in data.items() if k.startswith(prefix)}
        e['bundle']=digest;e['skill_digest']=tree_hash(skillfiles)
        e['package_source']=display(root,home)
        e['upstream']=upstream(root) or next((upstream(checkout) for _,package,checkout in packages if package==root),None)
        e['notices']=sorted(k for k in data if NOTICE.match(Path(k).name))
        valid.append(e)
    used={e['bundle'] for e in valid};bundles={k:v for k,v in bundles.items() if k in used}
    names=collections.defaultdict(list)
    for e in valid:names[e['name']].append(e)
    variants={k:[{'digest':d,'entries':[e['id'] for e in es if e['skill_digest']==d]} for d in sorted({e['skill_digest'] for e in es})] for k,es in sorted(names.items()) if len({e['skill_digest'] for e in es})>1}
    duplicates=collections.defaultdict(list)
    for e in valid:duplicates[e['skill_digest']].append(e['id'])
    manifest={'schema':SCHEMA,'entries':valid,'summary':{'entries_by_tool':dict(collections.Counter(e['tool'] for e in valid)),
       'entries':len(valid),'unique_skill_payloads':len(duplicates),'bundles':len(bundles),
       'variant_names':len(variants),'bytes':sum(len(data) for files in bundles.values() for data,_ in files.values())},
       'variants':variants,'exact_duplicates':{k:v for k,v in sorted(duplicates.items()) if len(v)>1},
       'configuration':configurations(home),
       'bundle_files':{d:{k:{'sha256':sha(v[0]),'executable':v[1]} for k,v in sorted(fs.items())} for d,fs in sorted(bundles.items())}}
    exclusions=sorted({(x['source'],x['reason']) for x in excluded})
    report={'schema':SCHEMA,'exclusions':[{'source':s,'reason':r} for s,r in exclusions],
      'outside_scope':['credential/auth stores','personal chats and raw memories','global/private assistant instructions','unregistered project folders','plugin hooks and MCP registrations','runtime dependencies and generated binaries']}
    generated={'inventory.json':dump(manifest),'exclusions.json':dump(report),'docs/catalog.md':render_catalog(manifest),
       **{'docs/usage/'+e['id']+'.md':render_usage(e) for e in valid}}
    changes=[]
    for rel,data in generated.items():
        p=repo/rel
        if not p.exists() or p.read_text()!=data:changes.append(rel)
    for digest,fs in bundles.items():
        target=repo/'bundles'/digest
        if not target.exists():changes.append('bundles/'+digest)
        else:
            for rel,(data,x) in fs.items():
                p=target/rel
                if not p.is_file() or sha(p.read_bytes())!=sha(data) or bool(p.stat().st_mode&stat.S_IXUSR)!=x:
                    raise ValueError('Existing immutable bundle was modified: '+digest+'/'+rel)
    oldids=[]
    if (repo/'inventory.json').exists():
        old=json.loads((repo/'inventory.json').read_text());oldids=sorted({e['id'] for e in old['entries']}-{e['id'] for e in valid})
    print(dump({'mode':'apply' if args.apply else 'dry-run','summary':manifest['summary'],
       'changed_outputs':len(changes),'removed_entries':oldids,'exclusions':len(exclusions)}))
    if not args.apply:return
    if not valid:raise ValueError('No valid local skills; refusing an empty export')
    if oldids and not args.allow_retire:
        raise ValueError('Source entries disappeared. Review the dry run; --allow-retire is required to retire them, especially on a different computer.')
    # Ownership marker prevents destructive writes into an unrelated directory.
    marker=repo/'.skills-export.json'
    if repo.exists() and any(repo.iterdir()) and not marker.exists():
        allowed={'tools','docs','README.md','.gitignore','RIGHTS.md','.git'}
        if any(p.name not in allowed for p in repo.iterdir()):raise ValueError('Unmanaged export destination')
    repo.mkdir(parents=True,exist_ok=True)
    if marker.exists() and json.loads(marker.read_text())!={'schema':SCHEMA,'owner':'personal-ai-skills-export'}:raise ValueError('Invalid ownership marker')
    for digest,fs in bundles.items():
        target=repo/'bundles'/digest
        if target.exists():continue
        with tempfile.TemporaryDirectory(prefix='.bundle-',dir=repo) as td:
            stage=Path(td)/'payload';stage.mkdir()
            for rel,(data,x) in fs.items():
                p=stage/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data);p.chmod(0o755 if x else 0o644)
            target.parent.mkdir(parents=True,exist_ok=True);stage.rename(target)
    # Keep old bundles for rollback, but remove generated usage pages for retired entries.
    for oldid in oldids:
        page=repo/'docs/usage'/f'{oldid}.md'
        if page.exists():page.unlink()
    for rel,data in generated.items():
        p=repo/rel
        if not p.exists() or p.read_text()!=data:write(p,data)
    write(marker,dump({'schema':SCHEMA,'owner':'personal-ai-skills-export'}))


def verify(repo):
    inv=json.loads((repo/'inventory.json').read_text())
    if inv['schema']!=SCHEMA:raise ValueError('Unsupported inventory schema')
    for digest,files in inv['bundle_files'].items():
        if not re.fullmatch(r'[a-f0-9]{64}',digest):raise ValueError('Unsafe bundle identifier')
        for rel in files:
            if Path(rel).is_absolute() or '..' in Path(rel).parts:raise ValueError('Unsafe archive file path')
        root=repo/'bundles'/digest
        if has_symlink(root):raise ValueError('Symlinked archive bundle')
        seen=set()
        for d,ds,fs in os.walk(root,followlinks=False):
            for n in ds:
                if (Path(d)/n).is_symlink():raise ValueError('Archive directory symlink')
            for n in fs:
                p=Path(d)/n;rel=p.relative_to(root).as_posix();seen.add(rel)
                if p.is_symlink() or rel not in files:raise ValueError('Unexpected archive file')
                data=p.read_bytes();f=files[rel]
                if sha(data)!=f['sha256'] or bool(p.stat().st_mode&stat.S_IXUSR)!=f['executable']:raise ValueError('Archive hash/mode mismatch: '+rel)
                if secret_reason(data):raise ValueError('Credential-shaped archive content: '+rel)
        if seen!=set(files):raise ValueError('Missing archive file')
        if sha(dump(files).encode())!=digest:raise ValueError('Bundle identity mismatch')
    for e in inv['entries']:
        if e['bundle'] not in inv['bundle_files']:raise ValueError('Unknown bundle')
        rel=Path(e['skill_rel'])
        if rel.is_absolute() or '..' in rel.parts:raise ValueError('Unsafe skill path')
        root=repo/'bundles'/e['bundle']/rel
        if not (root/'SKILL.md').is_file():raise ValueError('Missing skill instructions')
    print(dump({'verified_entries':len(inv['entries']),'verified_bundles':len(inv['bundle_files'])}))
    return inv


def install(args):
    repo=Path(args.repo).resolve();inv=verify(repo)
    home=Path(args.home).expanduser().resolve()
    entries={e['id']:e for e in inv['entries']}
    chosen=[entries[x] for x in args.id] if args.id else []
    if not chosen:raise ValueError('Choose one or more --id values from docs/catalog.md. No implicit variant selection.')
    defaults={'codex':home/'.agents/skills','cursor':home/'.cursor/skills','claude':home/'.claude/skills'}
    destination=Path(args.dest).expanduser().absolute() if args.dest else defaults[args.tool]
    store=Path(args.store).expanduser().absolute() if args.store else home/'.local/share/personal-ai-skills'
    if any(has_symlink(base) for base in [destination,store,store/'bundles']):raise ValueError('Destination/store has a symlink component')
    for p in [destination,store]:
        for rels in ROOTS.values():
            for rel in rels:
                src=home/rel
                if under(p.resolve(),src.resolve()) and p.resolve()!=defaults[args.tool].resolve():
                    raise ValueError('Installation would modify a source skill tree')
        if under(repo,p.resolve()) or under(p.resolve(),repo):raise ValueError('Installation overlaps the export repository')
        for protected in ['.codex/plugins','.cursor/plugins','.claude/plugins','.cursor/skills-cursor','.codex/skills/.system',
                          *[rel for roots in MARKETPLACE_ROOTS.values() for rel in roots]]:
            if under(p.resolve(),(home/protected).resolve()):raise ValueError('Installation targets managed source cache/system directory')
    if under(destination.resolve(),store.resolve()) or under(store.resolve(),destination.resolve()):raise ValueError('Skill directory and bundle store must be separate')
    manifest_path=store/'installations.json'
    state=json.loads(manifest_path.read_text()) if manifest_path.exists() else {'schema':SCHEMA,'links':{}}
    plan=[];names={}
    for e in chosen:
        name=e['name']
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*',name):raise ValueError('Skill name requires manual host adaptation: '+e['id'])
        if name in names:
            if names[name]!=e['skill_digest']:raise ValueError('Conflicting variants selected for '+name)
            continue
        names[name]=e['skill_digest']
        target=store/'bundles'/e['bundle']/e['skill_rel'];link=destination/name
        key=str(link)
        if link.exists() or link.is_symlink():
            if not link.is_symlink() or key not in state['links'] or os.readlink(link)!=state['links'][key]['target']:
                raise ValueError('Refusing to replace unmanaged installed skill: '+key)
        if link.name.lower()=='synced' or link.name.lower().startswith('anthropic-skills'):raise ValueError('Reserved host skill name')
        plan.append({'entry':e['id'],'link':str(link),'target':str(target),'action':'unchanged' if link.is_symlink() and os.readlink(link)==str(target) else 'link'})
    # Compare names before adding a parent skill that recursively contains child skills.
    for a in chosen:
        for b in chosen:
            if a['id']!=b['id'] and a['bundle']==b['bundle'] and a['skill_rel']!=b['skill_rel'] and under(Path(b['skill_rel']),Path(a['skill_rel'])):
                raise ValueError('Parent/child skill overlap selected; install only the parent bundle entry or individual children')
    print(dump({'mode':'apply' if args.apply else 'dry-run','plan':plan}))
    if not args.apply:return
    # New store must be empty or owned by this installer.
    if store.exists() and any(store.iterdir()) and not manifest_path.exists():raise ValueError('Refusing unmanaged bundle store')
    store.mkdir(parents=True,exist_ok=True);destination.mkdir(parents=True,exist_ok=True)
    for item in plan:
        e=entries[item['entry']];bundle=store/'bundles'/e['bundle']
        if has_symlink(bundle):raise ValueError('Local bundle path has a symlink component')
        if not bundle.exists():
            bundle.parent.mkdir(parents=True,exist_ok=True);shutil.copytree(repo/'bundles'/e['bundle'],bundle)
        else:
            # Never replace edited local copies or follow local injected symlinks.
            actual={}
            for d,ds,fs in os.walk(bundle,followlinks=False):
                if any((Path(d)/n).is_symlink() for n in ds+fs):raise ValueError('Local bundle has symlinks')
                for n in fs:
                    p=Path(d)/n;actual[p.relative_to(bundle).as_posix()]={'sha256':sha(p.read_bytes()),'executable':bool(p.stat().st_mode&stat.S_IXUSR)}
            if actual!=inv['bundle_files'][e['bundle']]:raise ValueError('Local bundle was modified; preserve edits and choose another store')
        link=Path(item['link'])
        if item['action']!='unchanged':
            temp=link.with_name('.'+link.name+'.skills-link')
            if temp.exists() or temp.is_symlink():raise ValueError('Stale install staging link')
            temp.symlink_to(item['target'],target_is_directory=True);temp.replace(link)
        state['links'][str(link)]={'entry':e['id'],'target':item['target'],'bundle':e['bundle']}
    write(manifest_path,dump(state))


def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    for name in ['export','verify','install','list']:
        s=sub.add_parser(name);s.add_argument('--repo',default=str(REPO))
        if name in {'export','install'}:s.add_argument('--home',default=str(Path.home()));s.add_argument('--apply',action='store_true')
        if name=='export':s.add_argument('--allow-retire',action='store_true')
        if name=='list':
            s.add_argument('--name');s.add_argument('--tool',choices=['codex','cursor','claude','shared'])
        if name=='install':
            s.add_argument('--tool',required=True,choices=['codex','cursor','claude']);s.add_argument('--id',action='append',default=[]);s.add_argument('--dest');s.add_argument('--store')
    args=p.parse_args()
    try:
        if args.command=='export':export(args)
        elif args.command=='verify':verify(Path(args.repo).resolve())
        elif args.command=='list':
            inv=json.loads((Path(args.repo)/'inventory.json').read_text())
            text=[{k:e[k] for k in ['id','tool','name','source','skill_digest','kind']} for e in inv['entries'] if (not args.name or args.name.lower() in e['name'].lower()) and (not args.tool or args.tool==e['tool'])]
            print(dump(text))
        else:install(args)
    except (ValueError,KeyError,OSError,json.JSONDecodeError) as exc:
        print('ERROR: '+str(exc),file=sys.stderr);return 1
    return 0

if __name__=='__main__':sys.exit(main())
