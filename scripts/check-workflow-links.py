#!/usr/bin/env python3
"""Read-only, standard-library portability checks. Static checks do not prove workflow quality."""
import argparse
import unicodedata
from pathlib import Path
import re
import tempfile
import unittest
from urllib.parse import unquote, urlsplit
import sys

LOCAL_INLINE = re.compile(r'`((?:references|scripts|tests|agents|licenses)/[^`\s]+)`')
MACHINE_PATH = re.compile(r'(?:/Users/|/home/[^/\s]+/|~/(?:\.agents|\.codex|\.claude|\.cursor)/)')
LINK = re.compile(r'\[[^\]]*\]\(([^\s)]+)(?:\s+"[^"\n]*")?\)')


def references(body):
    # Fenced examples are not instructions to open a file. Real links still need to be outside examples.
    body = re.sub(r'(?ms)^```.*?^```[^\n]*', '', body)
    yield from ((target, False) for target in LINK.findall(body))
    yield from ((target, True) for target in LOCAL_INLINE.findall(body))


def heading_ids(body):
    """GitHub-style ATX heading IDs for this package's Markdown subset.

    Inline markup is stripped; repeated IDs receive numeric suffixes. This is
    not a complete Markdown renderer. HTML/Setext heading support is not claimed.
    """
    body = re.sub(r'(?ms)^```.*?^```[^\n]*', '', body)
    used, ids = set(), set()
    for match in re.finditer(r'^ {0,3}#{1,6} +(.+?) *#* *$', body, re.M):
        text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', match.group(1))
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'(?<!\w)(__|_)(.+?)\1(?!\w)', r'\2', text)
        text = text.replace('`', '').replace('*', '')
        slug = ''.join(c for c in text.lower() if c in '-_ ' or unicodedata.category(c)[0] in 'LNM')
        slug = slug.replace(' ', '-')
        candidate, suffix = slug, 0
        while candidate in used:
            suffix += 1
            candidate = f'{slug}-{suffix}'
        used.add(candidate)
        ids.add(candidate)
    return ids


def check(root):
    root = Path(root).resolve()
    errors, edges = [], 0
    if not (root/'SKILL.md').is_file():
        return {'files': 0, 'references': 0, 'errors': ['Missing SKILL.md']}
    files = sorted(root.rglob('*'))
    for path in files:
        rel = path.relative_to(root)
        if path.is_symlink():
            errors.append(f'{rel}: symlinks are not portable package content')
            continue
        if not path.is_file():
            continue
        if path.suffix not in {'.md', '.yaml', '.yml'}:
            continue
        try:
            body = path.read_text(encoding='utf-8')
        except (OSError, UnicodeError) as exc:
            errors.append(f'{rel}: cannot read text: {exc}')
            continue
        if MACHINE_PATH.search(body):
            errors.append(f'{rel}: machine-specific home path')
        for target, root_relative in references(body):
            parsed = urlsplit(target)
            if parsed.scheme in {'https', 'http', 'mailto'}:
                continue
            if parsed.scheme or parsed.netloc:
                errors.append(f'{rel}: unsupported URI {target}')
                continue
            local = unquote(parsed.path)
            if not local and not parsed.fragment:
                continue
            edges += 1
            if local.startswith(('/', '~')):
                errors.append(f'{rel}: absolute local reference {target}')
                continue
            dest = ((root if root_relative else path.parent)/local) if local else path
            resolved = dest.resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                errors.append(f'{rel}: reference escapes package: {target}')
                continue
            if not dest.exists():
                errors.append(f'{rel}: missing reference {target}')
            elif parsed.fragment and dest.suffix == '.md' and dest.is_file():
                try:
                    anchors = heading_ids(dest.read_text(encoding='utf-8'))
                except (OSError, UnicodeError) as exc:
                    errors.append(f'{rel}: cannot read anchor target {target}: {exc}')
                else:
                    if unquote(parsed.fragment) not in anchors:
                        errors.append(f'{rel}: missing heading anchor {target}')
    return {'files': sum(p.is_file() for p in files), 'references': edges, 'errors': errors}


class PortableTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)/'package'
        self.root.mkdir()
        (self.root/'SKILL.md').write_text('# Test\n')

    def write(self, name, content):
        p=self.root/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(content)

    def test_minimal_package(self):
        self.assertEqual(check(self.root)['errors'], [])

    def test_missing_entry(self):
        (self.root/'SKILL.md').unlink()
        self.assertTrue(check(self.root)['errors'])

    def test_missing_transitive_reference(self):
        self.write('SKILL.md','[next](references/one.md)')
        self.write('references/one.md','[missing](two.md)')
        self.assertEqual(len(check(self.root)['errors']),1)
        self.write('references/two.md','Done')
        self.assertEqual(check(self.root)['errors'],[])

    def test_external_sibling_rejected_even_when_present(self):
        (self.root.parent/'other.md').write_text('External')
        self.write('SKILL.md','[other](../other.md)')
        self.assertTrue(any('escapes' in x for x in check(self.root)['errors']))

    def test_encoded_escape_rejected(self):
        self.write('SKILL.md','[other](%2E%2E/other.md)')
        self.assertTrue(any('escapes' in x for x in check(self.root)['errors']))

    def test_symlinks_rejected_even_internal(self):
        self.write('references/one.md','Okay')
        (self.root/'alias.md').symlink_to('references/one.md')
        self.assertTrue(any('symlink' in x for x in check(self.root)['errors']))

    def test_broken_link_rejected(self):
        (self.root/'alias.md').symlink_to('gone.md')
        self.assertTrue(check(self.root)['errors'])

    def test_machine_specific_path_rejected(self):
        self.write('SKILL.md','Read /Users/example/.agents/skills/source/SKILL.md')
        self.assertTrue(check(self.root)['errors'])

    def test_absolute_and_file_uri_rejected(self):
        for target in ('/tmp/other.md','file:///tmp/other.md','~/skills/other.md'):
            with self.subTest(target=target):
                self.write('SKILL.md',f'[other]({target})')
                self.assertTrue(check(self.root)['errors'])

    def test_external_urls_and_same_file_anchor_allowed(self):
        self.write('SKILL.md','# Top\n[source](https://example.org/something) [top](#top)')
        self.assertEqual(check(self.root)['errors'],[])

    def test_missing_same_file_anchor(self):
        self.write('SKILL.md', '# Actual\n[bad](#missing)')
        self.assertTrue(any('missing heading anchor' in e for e in check(self.root)['errors']))

    def test_cross_file_anchor(self):
        self.write('SKILL.md', '[good](references/one.md#hello-world)')
        self.write('references/one.md', '# Hello, **World**!\n')
        self.assertEqual(check(self.root)['errors'], [])
        self.write('references/one.md', '# Renamed\n')
        self.assertTrue(check(self.root)['errors'])

    def test_duplicate_and_encoded_heading_ids(self):
        self.write('SKILL.md', '# Café\n# Café\n[first](#caf%C3%A9) [second](#caf%C3%A9-1)')
        self.assertEqual(check(self.root)['errors'], [])

    def test_heading_preserves_identifier_underscores(self):
        self.write('SKILL.md', '# The `foo_bar` API and _notes_\n[ok](#the-foo_bar-api-and-notes)')
        self.assertEqual(check(self.root)['errors'], [])

    def test_fenced_heading_is_not_an_anchor(self):
        self.write('SKILL.md', '```md\n# Hidden\n```\n[bad](#hidden)')
        self.assertTrue(check(self.root)['errors'])

    def test_inline_paths_from_package_root(self):
        self.write('references/one.md','Read `scripts/check.py`.')
        self.assertTrue(check(self.root)['errors'])
        self.write('scripts/check.py','print("okay")')
        self.assertEqual(check(self.root)['errors'],[])

    def test_reference_inside_example_not_required(self):
        self.write('SKILL.md','```md\n[x](missing.md)\n```')
        self.assertEqual(check(self.root)['errors'],[])

    def test_unlinked_markdown_is_checked_too(self):
        self.write('references/unlinked.md','[bad](absent.md)')
        self.assertTrue(check(self.root)['errors'])


if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    else:
        parser=argparse.ArgumentParser(description=__doc__)
        parser.add_argument('root',nargs='?',type=Path,default=Path(__file__).resolve().parents[1])
        args=parser.parse_args()
        result=check(args.root)
        print(f"Checked {result['files']} files and {result['references']} local references.")
        print('\n'.join(result['errors']) or 'Package references are self-contained. Runtime and behavioral verification remain separate.')
        sys.exit(bool(result['errors']))
