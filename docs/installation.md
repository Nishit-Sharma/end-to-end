# Install selected skills

**Optional archive workflow.** This guide manages the historical full collection. The default portable end-to-end setup is in [end-to-end.md](end-to-end.md); it does not require exporting, sharing, or installing every archived skill.

Use Python 3. The export and installer use its standard library. The install mechanism uses filesystem symlinks and was tested on macOS. Linux should support the same layout. Windows requires working symlink permissions; this version does not provide a copy-mode fallback or claim Windows validation.

## Discovery paths

| Tool | This installer's destination | Invocation |
| --- | --- | --- |
| Codex | `~/.agents/skills/<name>` | Ask Codex to use `$name`, or select the skill in its interface. |
| Cursor | `~/.cursor/skills/<name>` | Type `/` in Agent chat and select the skill. |
| Claude Code | `~/.claude/skills/<name>` | Use `/name` in a local Claude Code session. |

These paths follow the official [Codex skill documentation](https://developers.openai.com/codex/skills), [Cursor skill documentation](https://cursor.com/docs/skills), and [Claude Code skill documentation](https://code.claude.com/docs/en/skills), checked on October 4, 2026. Cursor also reads user skills from `~/.agents/skills` and compatibility directories for Claude and Codex. Installing a Codex skill there can also make it visible in Cursor.

The original Mac has additional files under `~/.codex/skills`, `~/.cursor/skills-cursor`, and plugin caches. Those are archived as sources. The installer does not overwrite app-managed system skills or caches. Restart the destination app or open a new session, then confirm the selected skill appears. Filesystem installation tests do not prove that a particular app version loaded a skill.

## Set up the full shared collection

Use `python3 tools/share_skills.py` to preview shared setup, then repeat with `--apply`. It preserves existing shared skills, adds missing primary names, retains distinct payload alternatives, and adds Claude Code discovery links. Codex and Cursor use the shared directory directly; Claude follows its own skill links. See [shared-skills.md](shared-skills.md) for selection rules and limitations. Use the selected installer below when you want a specific active variant instead.

## Choose a version

```sh
python3 tools/skills.py list --name motion
python3 tools/skills.py list --name frontend-aio --tool codex
```

The stable entry ID identifies a source location. Its digest identifies the exported content. A shared alias may contain the same instructions as a tool-local skill. Choose one version per skill name. The catalog and `inventory.json` retain every recorded variant so a conflict cannot disappear behind an arbitrary winner.

```sh
python3 tools/skills.py install --tool codex --id codex-f61fe8850d69
python3 tools/skills.py install --tool codex --id codex-f61fe8850d69 --apply
python3 tools/skills.py install --tool claude --id shared-17f58ad3821c --apply
```

Run the preview without `--apply` first. Repeat `--id` for several selected skills. The installer refuses a selection with different payloads under one name. Parent bundles that contain nested skills can overlap with their child entries, so select the parent or the children, not both. Names containing spaces or other unsupported characters require manual adaptation; the archive keeps those original names.

## Package files and tools

The installer copies each selected support bundle to `~/.local/share/personal-ai-skills/bundles/<digest>` and links the skill directory from there. This preserves relative paths to plugin scripts, references, assets, and sibling support code. It records only links it owns in `installations.json` in that store.

It does not execute setup scripts, register hooks, install MCP servers, connect apps, download dependencies, or add credentials. Read each usage page and the original `SKILL.md`. Install the original plugin in the destination app when the instructions refer to plugin tools. Authenticate through that app's normal connection flow.

The archived Cursor and Codex built-ins may rely on host-specific tools and policies. Prefer the destination app's current built-ins. A copied skill cannot recreate a native feature in another app.

Some original instructions contain `/Users/sharm1/...`, shell paths, or paths to local projects. The usage pages flag absolute Mac paths found in `SKILL.md`; this is a useful check, not a complete dependency analysis. Review referenced files too. Keep the archive unchanged and adapt a separate working copy when a path needs editing. The installer rejects later reuse of a modified bundle store, so use a new store or maintain the adapted skill outside its managed links.

Gstack includes source code and generated skill variants. Its platform executables, dependency directories, test responses, and private state are excluded. Rebuild its tools using the included source and the upstream setup instructions before invoking skills that need those executables. Other skills can also require Python, Node, Bun, a browser, or the original app's runtime. Do not assume the archive is a complete runtime distribution.

## Test an install without touching your apps

```sh
task_dir=$(mktemp -d)
python3 tools/skills.py install --tool codex \
  --id codex-f61fe8850d69 \
  --dest "$task_dir/skills" --store "$task_dir/store" --apply
```

Use a different temporary directory for each independent experiment. The installer refuses to replace unmanaged skill directories, follow user-created destination symlinks, or write inside source skill trees and managed caches.

## Refresh an installed selection or roll back

Pull the repository, run `verify`, and rerun the same install command. If the entry now points to a new bundle, the installer updates its own link and keeps the previous bundle. Existing unmanaged skills remain protected.

To roll back, use a separate clone or worktree at the earlier Git commit and install its entry into the same managed store. The prior manifest makes the existing link recognizable. Preserve any local bundle edits before doing this; the installer refuses to replace changed copies.

To remove an installed selection, delete only its symlink after confirming the recorded target in the store's `installations.json`. Do not recursively delete a pre-existing skills directory. The store can remain for future reuse.
