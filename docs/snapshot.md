# Initial export and verification

This records the October 4, 2026 export from Nishit's Mac. Future sync counts live in `inventory.json`; this initial report is historical.

The later [link repair and refresh](link-repair.md) restored local aliases, added explicit shared-variant discovery, and updated the archive. Its report has the new counts and repair outcomes.

| Source | Entries |
| --- | ---: |
| Codex | 371 |
| Cursor | 576 |
| Claude Code | 102 |
| Shared `~/.agents/skills` | 1,033 |
| Total | 2,082 |

Entries include local aliases, generated host variants, physical cache revisions, and shared mirror registrations. They are not a count of independent everyday workflows. There are 1,233 distinct skill payloads, 134 names with distinct versions, and 265 support bundles containing 9,067 files. Exact duplicates and variant membership are recorded in the inventory. No distinct usable variant was discarded because another copy had the same name.

The current bundle payload is 116,822,317 bytes. There are 89 preserved license or notice files across those bundles. Notice availability is recorded per entry; 1147 entries have no notice found in the inspected package or skill ancestors.

## Exclusions

The report has 869 exclusion records. Records can identify a directory or alias, so this is not a count of individual omitted files.

- 207 broken symlink records. Their targets were not present locally.
- 47 registered entries resolved outside approved skill/plugin roots, including project folders and private memory-derived skills. They were not followed.
- 37 test or fixture discovery/registration records.
- 60 dependency, build, test, or state directory records.
- 436 plugin sibling records outside the skill and support allowlist.
- 46 auth/config/state or unrelated file records, plus 10 host-configuration records outside skill directories.
- 18 nested discovery links were not crawled. Valid registered skills and package-internal resources were preserved through their approved physical sources or materialized within their package boundary.
- Three hidden state directories, four root assistant-instruction or task-state files, and one oversized generated executable were excluded.

The exporter does not scan top-level auth stores, personal session databases, chat trees, or raw memories for export. Those are out of scope by design. The workflow document summarizes limited local evidence without publishing those files.

Five upstream files were reviewed as harmless documentation or redaction examples and allowed by exact content hash. There were no unresolved credential-shaped content exclusions in the final bundle inventory. This describes the checks performed, not a guarantee that pattern scanning recognizes every possible private detail.

## Checks completed

- Eight automated tests passed in temporary directories. They cover dry runs, exact duplicates, distinct variants, external symlinks, internal resource links, credential rejection, unchanged exports, local updates, archive tampering, path traversal, unmanaged installs, source protection, retirement safeguards, and installation/reinstallation for all three tool layouts.
- Verification checked every current bundle file against its SHA-256 and executable flag, checked bundle identity, rejected symlinks and unexpected files, and checked all 2,082 skill instruction paths.
- An actual-source dry run reported zero changed outputs after export. Applying the unchanged export preserved identical inventory bytes.
- Frontend AIO and Unslop from the real archive were installed and reinstalled into isolated directories for Codex, Cursor, and Claude. Preview made no changes, references resolved, and reinstall reported unchanged links. Existing source installations were not modified.
- All generated usage-page links and locally authored documentation links resolved.
- The README was revised with the installed Unslop instructions at `~/.agents/skills/unslop/SKILL.md`.
- The local GitHub CLI returned authenticated user `Nishit-Sharma`, type `User`.

These are filesystem, export, documentation, and integration-layout checks. The three apps' live skill selectors, marketplace tools, and remote service connections were not exercised on a new computer. Follow AGENT_SETUP.md to complete that setup there.
