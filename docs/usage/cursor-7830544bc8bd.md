# tasks-build

Build a task from a Notion page URL. Fetches task details, marks it in progress, implements the work, and updates status in Notion.

Read the [complete installed instructions](../../bundles/e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94/skills/tasks-build/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $tasks-build for <your task and constraints>.`
- Cursor or Claude Code: `/tasks-build <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/notion-workspace/skills/tasks-build`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735/skills/tasks-build`.
- Package source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735`.
- Upstream repository: https://github.com/makenotion/cursor-notion-plugin.
- Stable archive entry: `cursor-7830544bc8bd`.
- Skill content SHA-256: `c5d53b54e77e663196616d488e226bce6b8d43698a4a903b0966565139ac47b3`.
- Support bundle: `e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-7830544bc8bd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
