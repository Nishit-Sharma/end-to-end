# codebase-design

Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary.

Read the [complete installed instructions](../../bundles/e67e70b6e5cf4119468c24657f53d1d6ab64c9664154827a45c5510724104f92/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $codebase-design for <your task and constraints>.`
- Cursor or Claude Code: `/codebase-design <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/codebase-design`.
- Resolved source: `~/.agents/skills/codebase-design`.
- Package source: `~/.agents/skills/codebase-design`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-61c8bec9446d`.
- Skill content SHA-256: `e67e70b6e5cf4119468c24657f53d1d6ab64c9664154827a45c5510724104f92`.
- Support bundle: `e67e70b6e5cf4119468c24657f53d1d6ab64c9664154827a45c5510724104f92`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-61c8bec9446d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
