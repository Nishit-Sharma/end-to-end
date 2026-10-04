# install-anti-slop

Install, configure, update, or upgrade vendored anti-slop Oxlint plugins. Use when adding anti-slop, picking up upstream rules or fixes, or migrating an existing installation while preserving local customizations.

Read the [complete installed instructions](../../bundles/1e1c3669c19d41e43312964736f0597c5e8bb3724e7135b915ef1c2db365f6c8/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $install-anti-slop for <your task and constraints>.`
- Cursor or Claude Code: `/install-anti-slop <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/install-anti-slop`.
- Resolved source: `~/.agents/skills/install-anti-slop`.
- Package source: `~/.agents/skills/install-anti-slop`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-1e9fb8856c16`.
- Skill content SHA-256: `1e1c3669c19d41e43312964736f0597c5e8bb3724e7135b915ef1c2db365f6c8`.
- Support bundle: `1e1c3669c19d41e43312964736f0597c5e8bb3724e7135b915ef1c2db365f6c8`.
- Notices: `assets/anti-slop/vendor/eslint-stylistic/LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-1e9fb8856c16
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


