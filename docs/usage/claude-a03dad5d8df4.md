# tdd

Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.

Read the [complete installed instructions](../../bundles/878943e25c6e87eaccbfe092547fbe81151e4808e7121c9e646445cb554f70c3/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $tdd for <your task and constraints>.`
- Cursor or Claude Code: `/tdd <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/tdd`.
- Resolved source: `~/.agents/skills/tdd`.
- Package source: `~/.agents/skills/tdd`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-a03dad5d8df4`.
- Skill content SHA-256: `878943e25c6e87eaccbfe092547fbe81151e4808e7121c9e646445cb554f70c3`.
- Support bundle: `878943e25c6e87eaccbfe092547fbe81151e4808e7121c9e646445cb554f70c3`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-a03dad5d8df4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
