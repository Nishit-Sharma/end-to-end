# gmail

Manage Gmail inbox triage, mailbox search, thread summaries, action extraction, reply drafting, and email forwarding through connected Gmail data. Use when the user wants to inspect a mailbox or thread, search email with Gmail query syntax, summarize messages, extract decisions and follow-ups, prepare replies or forwarded messages, or organize messages with explicit confirmation before send, archive, delete, or label actions.

Read the [complete installed instructions](../../bundles/d3e4493458e3d3856b6d43bf6f27561a01b6c0153bfe853d322a4e2cc850693c/skills/gmail/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gmail for <your task and constraints>.`
- Cursor or Claude Code: `/gmail <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/gmail`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/gmail/skills/gmail`.
- Package source: `~/.codex/.tmp/plugins/plugins/gmail`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-a4bc27df33ed`.
- Skill content SHA-256: `c5318ca80775781c75103b820c0a2f1e4fc2d9f12dfc4dacc87927d3ff8fe39c`.
- Support bundle: `d3e4493458e3d3856b6d43bf6f27561a01b6c0153bfe853d322a4e2cc850693c`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-a4bc27df33ed
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
