# One shared collection for local apps

**Optional archive workflow.** This guide manages the historical full collection. The default portable end-to-end setup is in [end-to-end.md](end-to-end.md); it does not require exporting, sharing, or installing every archived skill.

The shared collection lives in `~/.agents/skills`. Codex and Cursor discover that directory directly. Claude Code uses `~/.claude/skills`, so it receives links to the shared skills. The discovery behavior is documented by [Cursor](https://cursor.com/docs/skills) and [Claude Code](https://code.claude.com/docs/en/skills), checked on October 6, 2026. These are local machine paths; cloud agents need their own setup.

The October 6 setup added 107 primary skills, retained 13 additional distinct variants in `~/.agents/skill-variants`, and added 1,035 Claude discovery aliases. Existing custom skills and tool-local selections were preserved. The [refresh report](resync-2026-10-06.md) records the complete archive and verification results.

## Repeat the setup

Clone or pull this private repository, verify it, and preview the shared setup:

```sh
python3 tools/skills.py verify
python3 tools/share_skills.py --report /tmp/shared-skill-plan.json
python3 tools/share_skills.py --apply --report /tmp/shared-skill-result.json
python3 tools/share_skills.py
python3 tools/repair_links.py
```

The last two previews should propose no changes and report no broken links. After setting up shares on the source computer, export again so the inventory includes them:

```sh
python3 tools/skills.py export --apply
python3 tools/skills.py verify
```

The sharing command copies only verified, sanitized archive bundles into `~/.local/share/personal-ai-skills/bundles` and records the links in that store's `installations.json`. Full package structure stays intact, including sibling scripts, references, assets, and notices. Shared primary links and variant links point into that store. Claude aliases point at the shared skills. Source installations are not overwritten.

## How versions are chosen

Existing shared primary choices take precedence. For a missing name, the command prefers custom tool-local copies, then shared variants, then installed plugin caches and mirrors, followed by local plugin packages, marketplace checkouts, and built-ins. Within that policy it favors Codex, Cursor, then Claude. It uses an available `latest` cache pointer, numeric cache versions, or local modification time for hash revisions. Modification time is a local installed-copy heuristic, not proof of upstream release order. The full plan records every chosen archive entry.

Every distinct skill payload not already represented in the shared folders is retained under `skill-variants`. Those alternatives do not compete as primary skills. Existing Claude skills stay in place when they already cover a name. The command reports path conflicts rather than replacing them. It checks stored bundle integrity and refuses modified stores or symlinked destination paths. Review the plan when you want to change an existing active choice; use the selected installer or a separately backed-up local adaptation for that change.

## What sharing makes available

Sharing makes skill instructions and their exported support files accessible. A skill that calls native Codex or Cursor tools, an MCP server, or a connected service still needs that capability in the app where it is invoked. Copies of built-ins cannot recreate native features. Marketplace checkout copies can include maintainer workflows or plugins that are not enabled. Adding their instructions does not install or enable their services.

Names with unsupported characters are reported for adaptation and kept as variants when needed. Their archived instructions remain unchanged. Use a separate adapted copy if the destination app cannot invoke an original name. Different versions cannot all be primary under the same name.

Open a fresh session or reload skills in each installed app, then check its skill selector and a harmless representative invocation. The tests establish filesystem sharing, complete payload coverage, preserved local choices, relative resource paths, and repeatability. They do not establish that every dependency is available or that every app has loaded every native capability. Claude Code's CLI was absent on the source Mac, so its discovery paths were prepared without a runtime invocation test.
