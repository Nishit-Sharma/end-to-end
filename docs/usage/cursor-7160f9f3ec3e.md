# shell

Runs the rest of a /shell request as a literal shell command. Use only when the user explicitly invokes /shell and wants the following text executed directly in the terminal.

Read the [complete installed instructions](../../bundles/6369d1577ecd62837cfd5889381947ac1337eb1866ff2540947c17cce90315b8/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $shell for <your task and constraints>.`
- Cursor or Claude Code: `/shell <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.cursor/skills-cursor/shell`.
- Resolved source: `~/.cursor/skills-cursor/shell`.
- Package source: `~/.cursor/skills-cursor/shell`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-7160f9f3ec3e`.
- Skill content SHA-256: `6369d1577ecd62837cfd5889381947ac1337eb1866ff2540947c17cce90315b8`.
- Support bundle: `6369d1577ecd62837cfd5889381947ac1337eb1866ff2540947c17cce90315b8`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-7160f9f3ec3e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
