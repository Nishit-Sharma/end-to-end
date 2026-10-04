# pr

Use when writing a PR body.

Read the [complete installed instructions](../../bundles/305c1b5803cf9a071bcd9a27f18a59195ec008f5ddfaf10240e711e3bbe1f5a8/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $pr for <your task and constraints>.`
- Cursor or Claude Code: `/pr <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/pr`.
- Resolved source: `~/.agents/skills/pr`.
- Package source: `~/.agents/skills/pr`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-379ae3a8eccd`.
- Skill content SHA-256: `305c1b5803cf9a071bcd9a27f18a59195ec008f5ddfaf10240e711e3bbe1f5a8`.
- Support bundle: `305c1b5803cf9a071bcd9a27f18a59195ec008f5ddfaf10240e711e3bbe1f5a8`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-379ae3a8eccd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
