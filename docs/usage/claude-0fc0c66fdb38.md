# migrate-to-codex

Migrate supported instruction files, skills, agents, and MCP config into Codex project and global files.

Read the [complete installed instructions](../../bundles/f93793ee7017a7c2fa82e4f371d2ae613d0e2224a7cbae4618b29a7f5b49d1f1/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $migrate-to-codex for <your task and constraints>.`
- Cursor or Claude Code: `/migrate-to-codex <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/migrate-to-codex`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/migrate-to-codex`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/migrate-to-codex`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-0fc0c66fdb38`.
- Skill content SHA-256: `f93793ee7017a7c2fa82e4f371d2ae613d0e2224a7cbae4618b29a7f5b49d1f1`.
- Support bundle: `f93793ee7017a7c2fa82e4f371d2ae613d0e2224a7cbae4618b29a7f5b49d1f1`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-0fc0c66fdb38
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
