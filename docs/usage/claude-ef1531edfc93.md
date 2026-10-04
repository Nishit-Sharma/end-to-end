# writing-for-agents

Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md.

Read the [complete installed instructions](../../bundles/67523a6b4ea534d89ede1e4ad53c2c78e9655a7f21dd35269096cd639a0829a4/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $writing-for-agents for <your task and constraints>.`
- Cursor or Claude Code: `/writing-for-agents <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/writing-for-agents`.
- Resolved source: `~/.agents/skills/writing-for-agents`.
- Package source: `~/.agents/skills/writing-for-agents`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-ef1531edfc93`.
- Skill content SHA-256: `67523a6b4ea534d89ede1e4ad53c2c78e9655a7f21dd35269096cd639a0829a4`.
- Support bundle: `67523a6b4ea534d89ede1e4ad53c2c78e9655a7f21dd35269096cd639a0829a4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-ef1531edfc93
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
