# create-page

Create a new Notion page, optionally under a specific parent. Automatically structures content based on page type (meeting notes, project pages, etc.).

Read the [complete installed instructions](../../bundles/e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94/skills/create-page/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-page for <your task and constraints>.`
- Cursor or Claude Code: `/create-page <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735/skills/create-page`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735/skills/create-page`.
- Package source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735`.
- Upstream repository: https://github.com/makenotion/cursor-notion-plugin.
- Stable archive entry: `cursor-eb7941ece75f`.
- Skill content SHA-256: `f160a3e1d971f125d52a053092d5ca4eb877bc39b7b26eea27f26e8b37a1428b`.
- Support bundle: `e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-eb7941ece75f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
