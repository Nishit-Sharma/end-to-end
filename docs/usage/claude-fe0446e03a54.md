# animate

Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what purpose, which tool, which properties, which curve and duration, how it interrupts, how it exits. Writes the implementation. Use when asked to animate something, add motion, make a component feel alive, or build a transition. For critiquing existing motion use review-animations; for auditing a whole codebase use improve-animations.

Read the [complete installed instructions](../../bundles/c55cd1cf562aca51db81f56285f73ae1809d5f316b94358eb8e40cceb5e965bc/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $animate for <your task and constraints>.`
- Cursor or Claude Code: `/animate <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/animate`.
- Resolved source: `~/.agents/skills/animate`.
- Package source: `~/.agents/skills/animate`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-fe0446e03a54`.
- Skill content SHA-256: `c55cd1cf562aca51db81f56285f73ae1809d5f316b94358eb8e40cceb5e965bc`.
- Support bundle: `c55cd1cf562aca51db81f56285f73ae1809d5f316b94358eb8e40cceb5e965bc`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-fe0446e03a54
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
