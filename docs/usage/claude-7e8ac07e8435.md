# find-animation-opportunities

Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't. Read-only; it proposes motion with exact values, it does not implement it. Use when the user asks "what could be animated here?" or wants to "make this feel more alive". For fixing existing animations, use improve-animations or review-animations instead.

Read the [complete installed instructions](../../bundles/3b3de2fed6eb8627eb69102d6d284f555e2eae4d9547ce06837ba08a0df6674e/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $find-animation-opportunities for <your task and constraints>.`
- Cursor or Claude Code: `/find-animation-opportunities <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/find-animation-opportunities`.
- Resolved source: `~/.agents/skills/find-animation-opportunities`.
- Package source: `~/.agents/skills/find-animation-opportunities`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-7e8ac07e8435`.
- Skill content SHA-256: `3b3de2fed6eb8627eb69102d6d284f555e2eae4d9547ce06837ba08a0df6674e`.
- Support bundle: `3b3de2fed6eb8627eb69102d6d284f555e2eae4d9547ce06837ba08a0df6674e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-7e8ac07e8435
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
