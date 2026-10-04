# pr

Use when writing a PR body.

Read the [complete installed instructions](../../bundles/891aab301964454d097011ba9b68bce06d8f26324bd00ac27c903c70f9ec74d9/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $pr for <your task and constraints>.`
- Cursor or Claude Code: `/pr <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/pr`.
- Resolved source: `~/.agents/skills/pr`.
- Package source: `~/.agents/skills/pr`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-379ae3a8eccd`.
- Skill content SHA-256: `891aab301964454d097011ba9b68bce06d8f26324bd00ac27c903c70f9ec74d9`.
- Support bundle: `891aab301964454d097011ba9b68bce06d8f26324bd00ac27c903c70f9ec74d9`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-379ae3a8eccd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
