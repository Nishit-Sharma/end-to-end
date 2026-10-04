#!/usr/bin/env python3
"""Repair dangling skill/mirror aliases from installed local copies. Dry run by default."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import tempfile

ROOTS = ['.agents/plugin-sources', '.agents/skills', '.agents/skill-variants',
         '.agents/agents', '.agents/commands', '.agents/tools', '.codex/skills',
         '.cursor/skills', '.cursor/skills-cursor', '.claude/skills']
PRUNE = {'.git', 'node_modules', '.venv', 'venv', '__pycache__', 'tests', 'test', 'fixtures'}


def under(p, root):
    return p == root or root in p.parents


def raw_target(link):
    return Path(os.path.abspath(link.parent / os.readlink(link)))


def version_key(p):
    m = re.fullmatch(r'(?:release_v)?(\d+(?:\.\d+)+)', p.name)
    return (bool(m), tuple(map(int, m[1].split('.'))) if m else (), p.stat().st_mtime_ns, p.name)


def safe_target(p, home):
    roots = [home / f'.{app}/plugins/cache' for app in ['codex', 'cursor', 'claude']]
    roots.append(home / '.cursor/extensions')
    actual = p.resolve()
    return any(under(actual, root) and root.resolve() == root for root in roots)


def plugin_versions(home):
    groups = {}
    for app in ['codex', 'cursor', 'claude']:
        cache = home / f'.{app}/plugins/cache'
        for family in sorted(cache.glob('*/*')):
            if not family.is_dir() or family.is_symlink():
                continue
            revisions = [p for p in family.iterdir() if p.is_dir() and not p.is_symlink()
                         and safe_target(p, home) and any(p.glob('*/plugin.json'))]
            if not revisions:
                continue
            latest = family / 'latest'
            preferred = latest.resolve() if latest.is_symlink() and latest.resolve() in revisions else max(revisions, key=version_key)
            groups[(app, family.parent.name, family.name)] = [preferred] + sorted(
                (p for p in revisions if p != preferred), key=version_key, reverse=True)
    return groups


def candidates(target, home, groups):
    key = None
    tail = None
    stable = home / '.agents/plugin-sources'
    if under(target, stable):
        parts = target.relative_to(stable).parts
        if len(parts) >= 3:
            key, tail = tuple(parts[:3]), Path(*parts[3:])
    for app in ['codex', 'cursor', 'claude']:
        cache = home / f'.{app}/plugins/cache'
        if under(target, cache):
            parts = target.relative_to(cache).parts
            if len(parts) >= 3:
                key, tail = (app, parts[0], parts[1]), Path(*parts[3:])
    for rel in ['.codex/.tmp/plugins/plugins', '.codex/.tmp/bundled-marketplaces/openai-bundled/plugins']:
        base = home / rel
        if under(target, base):
            parts = target.relative_to(base).parts
            if parts:
                key, tail = ('codex', None, parts[0]), Path(*parts[1:])
    if key:
        keys = [key] if key in groups else [k for k in groups if k[0] == key[0] and k[2] == key[2]]
        hits = [[v / tail for v in groups[k] if (v / tail).exists()
                 and safe_target(v / tail, home)] for k in keys]
        hits = [h for h in hits if h]
        # Never resolve an ambiguous provider by choosing the first matching name.
        return hits[0] if len(hits) == 1 else []
    ext = home / '.cursor/extensions'
    if under(target, ext):
        parts = target.relative_to(ext).parts
        m = re.fullmatch(r'(.+?)-(\d+(?:\.\d+)+)(.*)', parts[0]) if parts else None
        if m:
            hits = []
            for folder in ext.glob(m[1] + '-*'):
                n = re.fullmatch(re.escape(m[1]) + r'-(\d+(?:\.\d+)+)' + re.escape(m[3]), folder.name)
                p = folder / Path(*parts[1:])
                if n and not folder.is_symlink() and p.exists() and safe_target(p, home):
                    hits.append((tuple(map(int, n[1].split('.'))), p))
            return [p for _, p in sorted(hits, reverse=True)]
    return []


def links(home):
    result = []
    for rel in ROOTS:
        root = home / rel
        if root.is_symlink() or root.resolve() != root:
            continue
        for directory, children, files in os.walk(root, followlinks=False):
            children[:] = [n for n in children if n not in PRUNE]
            for name in children + files:
                p = Path(directory) / name
                if p.is_symlink():
                    result.append(p)
    return sorted(set(result))


def plan(home):
    groups = plugin_versions(home)
    dangling = [p for p in links(home) if not p.exists()]
    changes, retired, inherited = [], [], []
    replacements = {}
    # Fix containing package pointers first; their children may then resolve untouched.
    for link in sorted(dangling, key=lambda p: ('.agents/plugin-sources' not in str(p), len(p.parts), str(p))):
        old = os.readlink(link)
        target = raw_target(link)
        if any(part in {'tests', 'test', 'fixtures', '__fixtures__'} for part in target.parts):
            retired.append(dict(link=str(link), previous=old, reason='test/fixture alias is not a usable skill'))
            continue
        future = target
        for parent, replacement in sorted(replacements.items(), key=lambda x: len(x[0].parts), reverse=True):
            if under(target, parent):
                future = replacement / target.relative_to(parent)
                break
        if future.exists() and safe_target(future, home):
            inherited.append(str(link))
            continue
        found = candidates(future, home, groups)
        if found:
            selected = found[0]
            changes.append(dict(link=str(link), previous=old, target=str(selected)))
            replacements[link] = selected
        else:
            # Only aliases are retired. Source directories/files are never modified.
            retired.append(dict(link=str(link), previous=old,
                                reason='no unambiguous installed target at the same package-relative path'))
    return dict(schema=1, scanned_roots=ROOTS, broken_before=len(dangling),
                changes=changes, restored_by_parent=inherited, retired=retired)


def apply(home, result):
    backup = home / '.agents/backups/link-repair' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    if not result['changes'] and not result['retired']:
        return None
    manifest = home / '.agents/.skill-aggregation-manifest.tsv'
    rows = None
    if manifest.exists():
        if manifest.is_symlink():
            raise ValueError('Refusing symlinked aggregation manifest')
        with manifest.open(newline='') as handle:
            reader = csv.DictReader(handle, delimiter='\t')
            if reader.fieldnames != ['kind', 'source', 'destination']:
                raise ValueError('Unexpected aggregation manifest header')
            rows = list(reader)
    # Preflight every mutation before making any of them.
    for row in result['changes'] + result['retired']:
        p = Path(row['link'])
        if not p.is_symlink() or p.exists() or os.readlink(p) != row['previous']:
            raise ValueError('Link changed since planning: ' + str(p))
        if not any(under(p, home / root) for root in ROOTS):
            raise ValueError('Destination outside skill/mirror roots: ' + str(p))
        if row in result['changes'] and (not Path(row['target']).exists()
                                        or not safe_target(Path(row['target']), home)):
            raise ValueError('Target disappeared or escaped approved roots: ' + row['target'])
    backup.mkdir(parents=True)
    (backup / 'report.json').write_text(json.dumps(result, indent=2) + '\n')
    if rows is not None:
        shutil.copy2(manifest, backup / manifest.name)
    for row in result['retired']:
        p = Path(row['link'])
        saved = backup / 'retired' / p.relative_to(home)
        saved.parent.mkdir(parents=True, exist_ok=True)
        p.rename(saved)
    for row in result['changes']:
        p = Path(row['link'])
        saved = backup / 'previous' / p.relative_to(home)
        saved.parent.mkdir(parents=True, exist_ok=True)
        saved.symlink_to(row['previous'])
        # Place temporary link in the destination directory for atomic replacement.
        fd, tmp = tempfile.mkstemp(prefix='.link-repair-', dir=p.parent)
        os.close(fd)
        os.unlink(tmp)
        temporary = Path(tmp)
        try:
            temporary.symlink_to(row['target'])
            temporary.replace(p)
        finally:
            if temporary.is_symlink():
                temporary.unlink()
    if rows is not None:
        changed = {r['link']: r['target'] for r in result['changes']}
        retired = {r['link'] for r in result['retired']}
        fd, tmp = tempfile.mkstemp(prefix='.manifest-repair-', dir=manifest.parent)
        with os.fdopen(fd, 'w', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=['kind', 'source', 'destination'], delimiter='\t')
            writer.writeheader()
            for row in rows:
                if row['destination'] in retired:
                    continue
                if row['destination'] in changed:
                    row['source'] = changed[row['destination']]
                writer.writerow(row)
        Path(tmp).replace(manifest)
    remaining = [str(p) for p in links(home) if not p.exists()]
    if remaining:
        raise ValueError('Remaining dangling links: ' + json.dumps(remaining))
    return str(backup)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--home', type=Path, default=Path.home())
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    home = args.home.expanduser().resolve()
    result = plan(home)
    if args.report:
        args.report.write_text(json.dumps(result, indent=2) + '\n')
    summary = dict(broken_before=result['broken_before'], changed_links=len(result['changes']),
                   restored_by_parent=len(result['restored_by_parent']), retired_links=len(result['retired']),
                   retired_by_root=dict(Counter(next(root for root in ROOTS if under(Path(r['link']), home/root)) for r in result['retired'])))
    if args.apply:
        summary['backup'] = apply(home, result)
        summary['validated'] = True
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
