# Local link repair and archive refresh

On October 4, 2026, the local skill and shared mirror directories contained 552 dangling symlinks. The repair restored 433 of them and backed up and retired the other 119. A second scan found zero dangling links in the checked directories and proposed zero further changes.

| Outcome | Links |
| --- | ---: |
| Reconnected directly to installed package or extension versions | 39 |
| Restored through their repaired containing package pointer | 394 |
| Retired because no unambiguous installed target remained | 95 |
| Retired because they pointed into test or fixture trees | 24 |
| Total checked dangling links | 552 |

Of the recovered links, 133 were in the active shared skill catalog. The rest included variants and shared package, agent, command, or tool aliases. Repairing a tool alias does not enable that tool or restore a service sign-in.

## What changed locally

The repaired package pointers cover replaced Codex and Cursor plugin cache versions. Extension links now use the installed Python Environments 1.38.0 and Pencil 0.6.74 directories while keeping the same relative target paths.

The retired aliases include older Prisma skill paths missing from the installed package, three older Cloudflare variant paths, the missing native Plugin Creator skill, and unavailable Chrome and Finances package pointers. Related missing agent, command, and tool aliases were also retired. These capabilities were not recreated under a different skill name. The current installed packages remain intact.

The full path-level outcomes are in [link-repair.json](link-repair.json). Home paths are normalized to `~`. No target file contents, credentials, hooks, chat history, or internal assistant instructions are included in that report.

Previous symlinks and the local aggregation manifest were backed up under:

```text
~/.agents/backups/link-repair/20261004T063119.693019Z/
```

`report.json` identifies the original target of every changed or retired link. The `previous` tree holds replaced links, and `retired` holds removed aliases. Restore an alias only after its intended target exists again. The aggregation manifest was updated to retain the repaired extension targets and omit the retired aliases.

## What changed in the archive

The exporter now explicitly includes `~/.agents/skill-variants`, which the initial export did not scan as a catalog. Those registrations carry the `shared-variant` kind in the inventory. The change preserves the variants separately, including copies that are also available from physical plugin caches.

The refreshed export contains 3,303 entries: 411 Codex, 736 Cursor, 102 Claude Code, and 2,054 shared entries. These include duplicate registrations and versions, not 3,303 independent daily workflows. There are 1,645 unique skill payloads, 158 names with distinct content variants, and 294 current support bundles. No previously archived entry was removed. Earlier bundles remain available.

The [inventory](../inventory.json) has the current counts, and [exclusions](../exclusions.json) records the remaining scope and file-policy exclusions. The original counts in [snapshot.md](snapshot.md) remain a historical record.

The new exclusion report has zero broken-symlink records. It still excludes 383 registrations that resolve outside the approved skill and plugin roots, including additional aliases found in the variant catalog. These are scope exclusions, not broken links. Credential and history files, private assistant instructions, test fixtures, generated binaries, and unrelated plugin siblings remain excluded by the same export policy.

## Repeat the repair safely

The included [repair tool](../tools/repair_links.py) previews by default. Read the [manual repair guide](sync.md#repair-broken-local-links-before-exporting) before applying it. Repairs use the same installed package family and relative path, protect currently valid links, and back up every change. They do not download old packages or invent replacements for unavailable skills.

Temporary-directory tests cover package pointer repair, unchanged child aliases, extension replacement, manifest updates, backups and retirement, ambiguous providers, fixture rejection, external target rejection, concurrent link changes, and repeat runs. Export tests also cover variant registration and source protection.

All 15 tests passed. Archive verification checked all 294 current bundles and 3,303 entries, and every generated usage link resolved. An unchanged repeat export is checked before pushing. These checks establish filesystem and archive integrity; they do not exercise every skill's external service or the apps' live tool integrations.
