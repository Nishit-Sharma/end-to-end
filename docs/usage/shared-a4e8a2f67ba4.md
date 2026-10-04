# x-bookmarks

Syncs and searches the user's private local X/Twitter bookmark archive. Use whenever the user mentions their bookmarks, saved X posts, bookmarked links, design inspiration, saved components, or asks to reuse something they saved on X.

Read the [complete installed instructions](../../bundles/957b30c38f4dd4015b265168e55d0a8083c2b014f005df23a6890ed010cf1689/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $x-bookmarks for <your task and constraints>.`
- Cursor or Claude Code: `/x-bookmarks <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/x-bookmarks`.
- Resolved source: `~/.codex/skills/x-bookmarks`.
- Package source: `~/.codex/skills/x-bookmarks`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-a4e8a2f67ba4`.
- Skill content SHA-256: `957b30c38f4dd4015b265168e55d0a8083c2b014f005df23a6890ed010cf1689`.
- Support bundle: `957b30c38f4dd4015b265168e55d0a8083c2b014f005df23a6890ed010cf1689`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-a4e8a2f67ba4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
