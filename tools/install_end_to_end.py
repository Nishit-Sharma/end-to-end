#!/usr/bin/env python3
"""Verify or install only the portable end-to-end package. Preview by default."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys

REPO = Path(__file__).resolve().parents[1]


def no_symlinks(path):
    path = Path(os.path.abspath(path))
    for part in [*reversed(path.parents), path]:
        if part.is_symlink():
            raise ValueError(f'Symlink in path; preserve it and choose a separate destination: {part}')


def snapshot(root):
    root = Path(root)
    no_symlinks(root)
    if not root.is_dir():
        raise ValueError(f'Missing package directory: {root}')
    files, payload = {}, {}

    def traversal_error(error):
        raise error

    for directory, dirs, names in os.walk(root, followlinks=False, onerror=traversal_error):
        for name in sorted(dirs + names):
            path = Path(directory) / name
            mode = path.lstat().st_mode
            if stat.S_ISLNK(mode):
                raise ValueError(f'Symlink in package: {path.relative_to(root)}')
            if stat.S_ISDIR(mode):
                continue
            if not stat.S_ISREG(mode):
                raise ValueError(f'Non-regular package file: {path.relative_to(root)}')
            rel = path.relative_to(root).as_posix()
            data = path.read_bytes()
            files[rel] = {'sha256': hashlib.sha256(data).hexdigest(),
                          'executable': bool(mode & stat.S_IXUSR)}
            payload[rel] = data
    return files, payload


def verified_package(repo):
    repo = Path(repo).absolute()
    manifest_path = repo / 'end-to-end-manifest.json'
    no_symlinks(manifest_path)
    manifest = json.loads(manifest_path.read_text())
    if manifest.get('schema') != 1 or manifest.get('package') != 'end-to-end':
        raise ValueError('Unsupported end-to-end manifest')
    expected = manifest.get('files')
    if not isinstance(expected, dict) or 'SKILL.md' not in expected:
        raise ValueError('Missing package manifest files')
    for name in expected:
        path = Path(name)
        if path.is_absolute() or '..' in path.parts or path.as_posix() != name:
            raise ValueError('Unsafe package manifest path')
    files, payload = snapshot(repo / 'skills/end-to-end')
    if files != expected:
        raise ValueError('Package differs from manifest; review content and regenerate the manifest deliberately')
    return files, payload


def install(repo, destination, apply=False):
    files, payload = verified_package(repo)
    destination = Path(os.path.abspath(Path(destination).expanduser()))
    no_symlinks(destination)
    target = destination / 'end-to-end'
    no_symlinks(target)
    repository = Path(repo).resolve()
    if target == repository or repository in target.parents or target in repository.parents:
        raise ValueError('Destination overlaps the source repository')
    if target.exists():
        existing, _ = snapshot(target)
        if existing != files:
            raise ValueError('Existing end-to-end differs; preserved unchanged. Review and back it up before choosing a new destination.')
        return {'mode': 'apply' if apply else 'dry-run', 'action': 'unchanged',
                'target': str(target), 'files': len(files)}
    result = {'mode': 'apply' if apply else 'dry-run', 'action': 'install',
              'target': str(target), 'files': len(files)}
    if not apply:
        return result
    destination.mkdir(parents=True, exist_ok=True)
    no_symlinks(destination)
    # Exclusive creation never replaces another installation, even if one appeared after preview.
    target.mkdir(exist_ok=False)
    for name, data in payload.items():
        output = target / name
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open('xb') as stream:
            stream.write(data)
        output.chmod(0o755 if files[name]['executable'] else 0o644)
    actual, _ = snapshot(target)
    if actual != files:
        raise ValueError('Installed copy did not verify; preserve it for inspection')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=REPO)
    parser.add_argument('--verify', action='store_true', help='Only verify the curated package')
    parser.add_argument('--tool', choices=['codex', 'cursor', 'claude'], default='codex')
    parser.add_argument('--home', type=Path, default=Path.home(), help='Home directory, useful for isolated tests')
    parser.add_argument('--dest', type=Path, help='Explicit parent skill directory; creates only end-to-end inside it')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        if args.verify:
            if args.apply:
                raise ValueError('--verify cannot be combined with --apply')
            files, _ = verified_package(args.repo)
            result = {'verified_package': 'end-to-end', 'files': len(files)}
        else:
            relative = '.claude/skills' if args.tool == 'claude' else '.agents/skills'
            destination = args.dest if args.dest is not None else args.home.expanduser() / relative
            result = install(args.repo, destination, args.apply)
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, KeyError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
