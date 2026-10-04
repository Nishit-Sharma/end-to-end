# visualize

Use /visualize for creating compact charts, diagrams, or other visuals inline as part of the conversation itself. It chooses among Markdown tables, Mermaid, inline HTML, and other supported in-transcript forms. Use Canvas for durable artifacts outside the transcript that users may revisit, refine, or share. surfaces: - ide - local - cloud

Read the [complete installed instructions](../../bundles/d5c6a54bff30578e931d196f31f88f8439ea5ef1d805585f391b8f138392ae18/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $visualize for <your task and constraints>.`
- Cursor or Claude Code: `/visualize <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/visualize`.
- Resolved source: `~/.cursor/skills-cursor/visualize`.
- Package source: `~/.cursor/skills-cursor/visualize`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-6703053fe3db`.
- Skill content SHA-256: `d5c6a54bff30578e931d196f31f88f8439ea5ef1d805585f391b8f138392ae18`.
- Support bundle: `d5c6a54bff30578e931d196f31f88f8439ea5ef1d805585f391b8f138392ae18`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-6703053fe3db
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
