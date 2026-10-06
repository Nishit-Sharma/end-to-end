# statusline

Configure a custom status line in the CLI. Use when the user mentions status line, statusline, statusLine, CLI status bar, prompt footer customization, or wants to add session context above the prompt.

Read the [complete installed instructions](../../bundles/aba15ccc8e1036f95b975231089ef679a1bf919c927413f5a57fae3f1255df6c/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $statusline for <your task and constraints>.`
- Cursor or Claude Code: `/statusline <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/statusline`.
- Resolved source: `~/.cursor/skills-cursor/statusline`.
- Package source: `~/.cursor/skills-cursor/statusline`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-7bacb6aa21a8`.
- Skill content SHA-256: `aba15ccc8e1036f95b975231089ef679a1bf919c927413f5a57fae3f1255df6c`.
- Support bundle: `aba15ccc8e1036f95b975231089ef679a1bf919c927413f5a57fae3f1255df6c`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-7bacb6aa21a8
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

The original skill contains Mac-specific paths. Review and adapt those paths on the new computer before invocation. The archive preserves its original instructions.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
