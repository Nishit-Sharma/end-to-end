# Portable end-to-end setup

The maintained entry point is [`skills/end-to-end`](../skills/end-to-end/SKILL.md). Copy or install the whole folder. Its workflow and task-specific methods are self-contained; other installed skills are optional host capabilities rather than companion dependencies.

## Selective installer

`tools/install_end_to_end.py` is a Python 3 standard-library tool. It reads only the curated package and `end-to-end-manifest.json`; it does not read the historical inventory, scan home directories, execute skill scripts, fetch dependencies, or change plugins.

From the repository root:

```sh
python3 tools/install_end_to_end.py --verify
python3 tools/install_end_to_end.py --tool codex
python3 tools/install_end_to_end.py --tool codex --apply
python3 tools/install_end_to_end.py --tool codex
```

The first command verifies the complete file allowlist, hashes, and executable flags. The second previews. `--apply` is the only write mode. The final preview reports `unchanged` after an identical installation.

Destinations:

- `--tool codex` and `--tool cursor`: `~/.agents/skills/end-to-end`. One shared installation covers both hosts when they support this discovery path.
- `--tool claude`: `~/.claude/skills/end-to-end`. Inspect existing discovery before adding this copy. The installer does not create aliases or modify an existing alias.
- `--dest /path/to/skills`: creates only `/path/to/skills/end-to-end`.
- `--home /path/to/test-home`: uses an isolated home for the selected host's default layout.

A preview creates no files. A differing existing copy, any destination symlink, unexpected source file, or manifest mismatch causes an error. Unrelated skills remain untouched. The installer creates a new destination exclusively and never overwrites it. If a write is interrupted, any partial new directory is left for inspection; review it before retrying at a clean destination.

The copy-based installer needs no symlink permissions. It was tested in isolated homes on macOS. Windows and Linux live host discovery are not claimed; use the host's current supported directory and validate in a fresh session.

## Check without changing installed skills

Create a temporary test directory and use its resolved path on systems where the temporary-directory root is itself a symlink:

```sh
task_dir=$(python3 -c 'import tempfile,pathlib; print(pathlib.Path(tempfile.mkdtemp()).resolve())')
python3 tools/install_end_to_end.py --dest "$task_dir/skills"
python3 tools/install_end_to_end.py --dest "$task_dir/skills" --apply
python3 tools/install_end_to_end.py --dest "$task_dir/skills"
python3 "$task_dir/skills/end-to-end/scripts/check-workflow-links.py"
```

Run the package self-tests listed in [README.md](../README.md) and the full tool test suite. Filesystem installation does not establish discovery or model behavior. In a fresh session, select end-to-end and exercise a harmless representative request.

## Existing installation and future updates

An identical copy is left alone. A different existing directory or alias is never replaced automatically, even if it came from an earlier installer. Compare it with the new package, preserve local edits, and make a separately reviewed backup/replacement plan. A new `--dest` can be used for review without changing the active skill. Keep the old copy until the replacement is validated.

To refresh this repository, copy only a reviewed end-to-end package into `skills/end-to-end`, review its provenance and privacy, regenerate the explicit file manifest from the intended files and executable flags, then rerun checks. Do not use the broad archive exporter to refresh this package. Review the diff before any separately authorized commit or push.

The manifest is an integrity record, not a signature or a secret scanner. Review new files for private data and licensing before updating it. Do not copy evaluation reports, raw transcripts, bookmark exports, or backups into the package. Keep source attribution and applicable notices.

## Archive separation

`inventory.json`, `exclusions.json`, `bundles`, the generated catalog, historical reports, and the original archive tools remain unchanged. Their validation and rollback behavior still applies to the archive. The new manifest and installer intentionally do not claim that end-to-end is one of those historical inventory entries.

The old full-collection procedure is available in [ARCHIVE.md](../ARCHIVE.md), but it is not the default setup or a dependency of this workflow. No history rewriting or archive deletion is part of this update.
