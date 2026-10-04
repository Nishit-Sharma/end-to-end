# plugin-management

Discover and suggest relevant plugins, inspect app permissions and dependencies, and manage plugin connections or removal. Use when the user asks about plugins or when a task would materially benefit from an external app, account, service, or data source that available tools cannot access.

Read the [complete installed instructions](../../bundles/f47ac462e93aea0e1aaeca5a7e19596f1dc21607c55c0dcabc48ed9050c9aaf0/skills/plugin-management/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $plugin-management for <your task and constraints>.`
- Cursor or Claude Code: `/plugin-management <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/plugin-management/skills/plugin-management`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/plugin-management/0.1.0/skills/plugin-management`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/plugin-management/0.1.0`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-57debaf126a7`.
- Skill content SHA-256: `6b7e99032ded108fb1b3689daf4e5dee422e3704c8cd601ab1f4a96453c5e079`.
- Support bundle: `f47ac462e93aea0e1aaeca5a7e19596f1dc21607c55c0dcabc48ed9050c9aaf0`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-57debaf126a7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
