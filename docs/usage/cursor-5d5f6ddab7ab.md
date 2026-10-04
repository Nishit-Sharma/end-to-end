# create-task

Create a new task in the user's Notion tasks database with sensible defaults for due date, status, owner, and project.

Read the [complete installed instructions](../../bundles/e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94/skills/create-task/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-task for <your task and constraints>.`
- Cursor or Claude Code: `/create-task <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735/skills/create-task`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735/skills/create-task`.
- Package source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735`.
- Upstream repository: https://github.com/makenotion/cursor-notion-plugin.
- Stable archive entry: `cursor-5d5f6ddab7ab`.
- Skill content SHA-256: `93af9dd190b0affe1bf2943de418e44c1178567c7baf14198eed09bdb5556b20`.
- Support bundle: `e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-5d5f6ddab7ab
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
