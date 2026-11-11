# Manual export and sync

**Optional archive workflow.** This guide manages the historical full collection. The default portable end-to-end setup is in [end-to-end.md](end-to-end.md); it does not require exporting, sharing, or installing every archived skill.

The apps' installed local copies are the source. Update them through their normal installer or edit them locally, then export. No upstream downloads happen during export, and the tool does not run skill instructions or bundled scripts.

## What is scanned

The exporter scans `~/.codex/skills`, `~/.cursor/skills`, `~/.cursor/skills-cursor`, `~/.claude/skills`, and the shared `~/.agents/skills` and `~/.agents/skill-variants` catalogs. Shared variant registrations are marked separately in the inventory. It inventories physical plugin-cache revisions under each app, along with the existing shared plugin mirror. It follows registered shared skill links into approved local plugin roots, the registered extension skill paths, and Codex vendor skills. It also recognizes skill links created in its own default managed bundle store. It does not crawl every project or extension on disk.

It also reads physical marketplace checkouts under `~/.cursor/plugins/marketplaces`, `~/.claude/plugins/marketplaces`, the configured Codex temporary marketplace roots, and the primary Codex runtime marketplace. Only existing local packages named by a marketplace manifest are admitted. Relative sources must stay inside the checkout; remote URLs are not fetched. Cursor local plugin packages under `~/.cursor/plugins/local` are supported when they contain a plugin manifest. Staging directories, test fixtures, unregistered sibling projects, and escaping symlinks are excluded. Checkout entries use `marketplace-checkout`, while Cursor local packages use `local-plugin`.

A cache can contain older revisions or a disabled plugin. Such files are still local copies and remain in the archive. `inventory.json` includes a selected, sanitized view of Codex plugin enablement and Claude installed-plugin versions. That configuration is context, not an instruction to enable anything. Cache or marketplace checkout presence alone does not prove a plugin is enabled. Checkout copies may include maintainer skills that are useful for reference but need review before activation.

## Refresh marketplaces before exporting

The exporter archives available local bytes. Marketplace indexing and installing a newer plugin are separate operations. Use the apps' supported management controls first, then repair stale aliases and export. The October 6 [refresh report](resync-2026-10-06.md) records what succeeded and what remained limited.

```sh
codex plugin marketplace upgrade --json
cursor-agent plugin marketplace list --format json
cursor-agent plugin marketplace update vercel
cursor-agent plugin marketplace update claude-plugins-official
```

Use names from your own configured marketplace list. The Cursor CLI can refresh user marketplace indexes; its global official marketplace rejected that endpoint on this Mac. Open Cursor and use Customize to manage installed plugins through the app. Do not treat a successful index refresh as proof that every installed cache was upgraded. Claude Code's CLI was absent during this refresh, so its locally edited Vercel checkout was preserved. With Claude Code installed, use its normal plugin management flow; preserve local checkout edits before updating. These are manual maintenance steps, not a scheduled task.

## Which copy wins

No copy wins in the archive. The inventory preserves source entries, exact duplicate groups, and distinct content variants. Physical cache version names remain in source paths. Shared mirror entries preserve the revision the local mirror resolves to.

A later export replaces each source entry's recorded content with its current local bytes. Newly installed revisions gain entries. An apply run refuses to retire previously recorded entries unless you explicitly add `--allow-retire` after reviewing the dry run. Use that flag only for intentional removals. A different computer may have a smaller or differently arranged installation; its partial inventory must not silently replace the full archive. Removed or broken sources receive an exclusion when discoverable. An empty export is always refused. Previous bundle directories remain available for rollback. An install requires selected entry IDs and rejects incompatible versions under the same name.

If you use Nishit's existing local plugin mirror refresher, refresh that mirror before exporting so its aliases point to the copies you intend. The exporter does not run the refresher or change its symlinks. That script is a local maintenance tool, not a skill, and is not included here.

## Repair broken local links before exporting

Use the included repair tool when installed plugin or extension updates have left dangling aliases. Preview the plan first. Applying it changes local aliases, so review the counts and report before proceeding.

```sh
python3 tools/repair_links.py --report /tmp/skill-link-plan.json
python3 tools/repair_links.py --apply --report /tmp/skill-link-result.json
python3 tools/repair_links.py
```

The tool checks the apps' skill directories and the shared mirror's skills, variants, package pointers, agents, commands, and tool links. It reconnects only broken aliases. A containing package pointer can restore many child aliases without changing them. It never rewrites skill content, installs plugins, or enables hooks or schedules.

Replacement targets must stay in installed local plugin caches or the registered extension tree. The same package and relative path must exist. A valid cache `latest` pointer takes precedence; otherwise numeric cache versions take precedence over revision hashes. Hash revisions use local modification time, which is an installed-copy heuristic, not proof of upstream release order. Extension replacements retain the publisher, extension name, platform suffix, and relative path. Ambiguous providers are not guessed.

Missing or fixture aliases move into `~/.agents/backups/link-repair/<run>/retired`. Replaced links and the aggregation manifest also have backups there. The report lists every repair and retirement. The manifest updates so later maintenance does not use the old extension paths. Source installations and currently valid links stay intact. A retired alias means its old target was unavailable or unsuitable; its functionality has not been restored. Reinstall the original plugin if you need a package no longer installed locally.

After repair, a second dry run should show zero broken links and zero changes. Then run the normal export and verification commands. Keep the full local report out of the repository unless you have reviewed it for publication.

## Keep the shared collection complete

After exporting newly installed local copies, run `python3 tools/share_skills.py` and review its plan. Add `--apply` to fill missing shared primary names and retain uncovered variants. Claude discovery aliases are included. Existing choices remain intact. Run export once more to inventory the new shared registrations, then verify and commit. The [shared setup guide](shared-skills.md) explains the procedure. The separate local mirror script can also refresh commands and agent definitions; this repository's sharing command handles skills only.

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
