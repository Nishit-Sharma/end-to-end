# Manual export and sync

The apps' installed local copies are the source. Update them through their normal installer or edit them locally, then export. No upstream downloads happen during export, and the tool does not run skill instructions or bundled scripts.

## What is scanned

The exporter scans `~/.codex/skills`, `~/.cursor/skills`, `~/.cursor/skills-cursor`, `~/.claude/skills`, and the shared `~/.agents/skills` catalog. It inventories physical plugin-cache revisions under each app, along with the existing shared plugin mirror. It follows registered shared skill links into approved local plugin roots, the registered extension skill paths, and Codex vendor skills. It also recognizes skill links created in its own default managed bundle store. It does not crawl every project or extension on disk.

Temporary plugin roots are reached through registered catalog links. They are not treated as a reason to export the whole temporary marketplace. Test and fixture skill registrations are excluded and reported.

A cache can contain older revisions or a disabled plugin. Such files are still local copies and remain in the archive. `inventory.json` includes a selected, sanitized view of Codex plugin enablement and Claude installed-plugin versions. That configuration is context, not an instruction to enable anything. Cursor cache presence alone does not prove a plugin is enabled.

## Which copy wins

No copy wins in the archive. The inventory preserves source entries, exact duplicate groups, and distinct content variants. Physical cache version names remain in source paths. Shared mirror entries preserve the revision the local mirror resolves to.

A later export replaces each source entry's recorded content with its current local bytes. Newly installed revisions gain entries. An apply run refuses to retire previously recorded entries unless you explicitly add `--allow-retire` after reviewing the dry run. Use that flag only for intentional removals. A different computer may have a smaller or differently arranged installation; its partial inventory must not silently replace the full archive. Removed or broken sources receive an exclusion when discoverable. An empty export is always refused. Previous bundle directories remain available for rollback. An install requires selected entry IDs and rejects incompatible versions under the same name.

If you use Nishit's existing local plugin mirror refresher, refresh that mirror before exporting so its aliases point to the copies you intend. The exporter does not run the refresher or change its symlinks. That script is a local maintenance tool, not a skill, and is not included here.

## Safeguards

Export and install are dry runs unless `--apply` is supplied. Export refuses destinations that overlap source installations. Installation protects unmanaged skills, source skill subtrees, app caches, archive directories, and modified bundle stores. Bundles use SHA-256 identities and a manifest of every file's digest and executable flag. Verification rejects changed, missing, unexpected, or symlinked bundle files.

Registered top-level aliases must resolve inside the approved skill/plugin roots. Package-internal links can be materialized when they stay inside the same bundle boundary. Other nested links are left out and reported. Cycle checks prevent recursive traversal. No arbitrary external project directory is admitted by a symlink.

The file policy excludes authentication and configuration stores, private keys, environment secret files, local databases, personal history and memory trees, dependency caches, builds, test fixtures, and platform executables. High-confidence token patterns and secret-like literal assignments reject suspicious content without printing matched values. The scanner also runs before installation.

Five upstream files contain harmless documentation credentials or redaction examples. Their reviewed content hashes are explicitly recorded in `tools/skills.py`. Changing any byte removes that exception and requires a fresh scan. There are no path-only content exceptions.

Pattern checks cannot recognize every possible secret or private detail. Review the planned files and Git diff before pushing. Keep the repository private. Do not put credentials, customer data, internal prompts, chat exports, or personal notes inside an installed skill and assume a filename filter will understand them.

## Commands

```sh
python3 tools/skills.py export
python3 tools/skills.py export --apply
python3 tools/skills.py verify
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

Use `--home /path/to/test-home` and `--repo /path/to/export` for isolated tests. Do not point `--repo` at an app directory. Export produces a stable inventory without timestamps or machine identifiers, so unchanged inputs produce no generated diff.

Manual Git commits provide the history. The exporter never commits or pushes. When staging bundle changes, use `git add -f bundles` so an archived upstream `.gitignore` cannot hide files in its own package. Before a push, confirm the remote points to `Nishit-Sharma/personal-ai-skills` and that GitHub still reports the repository as private.
