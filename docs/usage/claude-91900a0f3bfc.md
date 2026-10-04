# improve-animations

Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or cheaper models) to execute. Read-only on source code — it plans improvements, it does not apply them. Use when the user asks to "improve the animations", "audit the motion", "make this app feel better", or wants a roadmap of animation fixes rather than a review of a single diff.

Read the [complete installed instructions](../../bundles/5fe93f8f755efbf5f13a5b8e4f7936f6dac6b8e32ac8466956ebdd7133c7ad3c/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $improve-animations for <your task and constraints>.`
- Cursor or Claude Code: `/improve-animations <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/improve-animations`.
- Resolved source: `~/.agents/skills/improve-animations`.
- Package source: `~/.agents/skills/improve-animations`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-91900a0f3bfc`.
- Skill content SHA-256: `5fe93f8f755efbf5f13a5b8e4f7936f6dac6b8e32ac8466956ebdd7133c7ad3c`.
- Support bundle: `5fe93f8f755efbf5f13a5b8e4f7936f6dac6b8e32ac8466956ebdd7133c7ad3c`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-91900a0f3bfc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
