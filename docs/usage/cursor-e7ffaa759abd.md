# sightmap-browser

Use when driving a live browser session with a sightmap — starting or navigating a Chrome session, taking annotated component snapshots to read page state, and interacting with elements by component ID or component query. Activate when a .sightmap/ directory is present and you need to observe or act on the running app.

Read the [complete installed instructions](../../bundles/38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273/skills/sightmap-browser/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sightmap-browser for <your task and constraints>.`
- Cursor or Claude Code: `/sightmap-browser <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/subtext/skills/sightmap-browser`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028/skills/sightmap-browser`.
- Package source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028`.
- Upstream repository: https://github.com/fullstorydev/subtext.
- Stable archive entry: `cursor-e7ffaa759abd`.
- Skill content SHA-256: `efe56d4a20d40bd369f1059bf050022a8ad98f3bfe52d838fd84d74007ee03b2`.
- Support bundle: `38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-e7ffaa759abd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
