# Optional full-archive setup

Run this procedure only when the user explicitly requests the historical full collection. For the portable end-to-end package, follow [AGENT_SETUP.md](AGENT_SETUP.md) instead.

# Instructions for an agent to install the full collection

Give an agent this file and ask it to install the collection on the new computer. Specify the destination apps, or use all three if Codex, Cursor, and Claude Code are installed.

> Set up my skills from this private repository for Codex, Cursor, and Claude Code. Read ARCHIVE_AGENT_SETUP.md and the linked guides. Copy the entire archive, preserve every version, install all compatible skills, protect existing local skills, and report anything that still needs a dependency or sign-in. Do not finish after installing only the example skill.

## Carry out the setup

1. Clone `Nishit-Sharma/personal-ai-skills` into a normal working directory outside any app's skill, plugin, or configuration directories. Verify the authenticated GitHub owner and repository visibility before fetching or pushing. Use the existing personal account; do not publish or create an organization repository.
2. Read [installation.md](docs/installation.md), [sync.md](docs/sync.md), [RIGHTS.md](RIGHTS.md), and [workflow.md](docs/workflow.md). Run `python3 tools/skills.py verify` and the included tests. Inspect `inventory.json` and `exclusions.json`. The clone already contains every exported bundle and distinct version. Preserve the full clone even when only one version of a skill will be active.
3. Inventory the new computer's skill directories before changing them. Identify installed apps, existing skills, original marketplace plugins, and available runtimes. Do not read or copy credentials, auth files, chats, or personal memory stores. Do not follow unrelated project symlinks.
4. Build an installation plan that accounts for every inventory entry. Group exact duplicates by `skill_digest`, and group conflicting variants by name. Record the selected entry for each app, the duplicate or version alternatives retained in the clone, and any dependency or host restriction. Save this plan in a local setup report outside the immutable `bundles` directories.
5. Treat `marketplace-checkout` entries as available source alternatives, not proof of an enabled installation. Some include upstream maintainer workflows. Review their purpose and dependencies before activation. For each app, prefer its custom tool-local skills, then the current shared aliases, then the app's own plugin copies. A shared alias shows the locally selected plugin revision from the source Mac. If only cache revisions are available, compare semantic version names where meaningful, then inspect version metadata and upstream provenance. Hash-like revision names do not establish which is newer. Never choose a version just because its hash sorts last. Use the current shared source as the default where it resolves the conflict, and record that choice.
6. For a complete shared setup, preview `python3 tools/share_skills.py --report /tmp/shared-skill-plan.json`, review its selections, then run it with `--apply`. It adds missing primary skills to `~/.agents/skills`, retains distinct alternatives in `~/.agents/skill-variants`, and adds missing Claude discovery aliases. Preserve its report and resolve names requiring adaptation. Existing local skills keep their current choices. If the plan requires different active choices, use the selected installer entries below. Install every valid compatible skill in the plan, not only Frontend AIO or Unslop. Use `tools/skills.py install` with the chosen entry IDs. Preview each batch before applying it. Repeat `--id` to install several skills. Install Codex skills into `~/.agents/skills`, Cursor skills into `~/.cursor/skills`, and Claude Code skills into `~/.claude/skills`. Cursor also reads Codex's shared destination, so avoid adding a redundant copy when that exact skill is already discoverable.
7. Account for collisions explicitly. The installer refuses unmanaged existing skills and conflicting versions with one name. Preserve an existing skill and compare it against the archive before deciding whether to replace it. If the setup request authorizes replacement, make a local backup and record the decision first. Do not bypass the tool's protection by deleting the existing directory. Instead, install to a separate staging directory and make the final reviewed replacement as a distinct setup action.
8. Handle nested bundles carefully. The installer rejects a parent entry and its child entries in the same batch. Select the parent if the host discovers its intended nested skills, or select individual children. Keep every source variant in the archive. Check the app's skill selector for duplicates rather than assuming a directory tree is enough. If names contain spaces or invalid characters, create a separate adapted local copy with a valid name and document the original entry and edits. Do not modify the archived original.
9. Restore dependencies through the destination apps' normal plugin and connection flows. Marketplace instructions that call MCP or native tools need the original plugin. Host-managed Cursor and Codex skills should use the destination app's current built-ins, with the archived version retained for reference. Install required runtimes and rebuild excluded generated executables when the relevant skill needs them. Read setup scripts before running them. Reconnect services through their normal sign-in flow; never transfer auth state from another computer. Do not enable hooks, schedules, telemetry, or external messaging merely because a skill contains those instructions.
10. Open a fresh session in each destination app. Confirm the installed names appear in its skill selector. Exercise representative harmless skills and verify their scripts and referenced files resolve. Count all planned entries as installed, covered by an identical installed copy, retained version alternative, provided by the app's native built-in, or blocked by a named dependency or host limitation. A filesystem link alone is not proof of usable tool integration.
11. Leave a setup report with counts by app, selected versions, exact duplicate coverage, backups, changed paths, plugin/runtimes installed, checks performed, and unresolved items. Give concrete next steps for any required sign-in. Do not claim everything is usable while a required plugin or runtime is missing.

## Command examples

These are examples of the install mechanism. The full setup must generate its selection from the inventory.

```sh
gh repo clone Nishit-Sharma/personal-ai-skills
cd personal-ai-skills
python3 tools/skills.py verify
python3 -m unittest discover -s tools -p 'test_*.py' -v
python3 tools/skills.py list --tool shared
python3 tools/skills.py list --name frontend-aio
python3 tools/skills.py install --tool codex \
  --id codex-f61fe8850d69 --id shared-17f58ad3821c
python3 tools/skills.py install --tool codex \
  --id codex-f61fe8850d69 --id shared-17f58ad3821c --apply
```

The complete archive can hold several versions of one skill. An app's active installation needs a deliberate version choice. Preserve the alternatives and document the choice; do not erase the versions to make the installer pass.
