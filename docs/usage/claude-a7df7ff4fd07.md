# spec-to-implementation

Turn product or tech specs into concrete Notion tasks. Breaks down spec pages into detailed implementation plans with clear tasks, acceptance criteria, and progress tracking.

Read the [complete installed instructions](../../bundles/e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94/skills/spec-to-implementation/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $spec-to-implementation for <your task and constraints>.`
- Cursor or Claude Code: `/spec-to-implementation <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/spec-to-implementation`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735/skills/spec-to-implementation`.
- Package source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735`.
- Upstream repository: https://github.com/makenotion/cursor-notion-plugin.
- Stable archive entry: `claude-a7df7ff4fd07`.
- Skill content SHA-256: `a5c01904080187a31f0a286df4d4e663dbd3c48407284d00b9e0bc4bb5dfbcdc`.
- Support bundle: `e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-a7df7ff4fd07
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
