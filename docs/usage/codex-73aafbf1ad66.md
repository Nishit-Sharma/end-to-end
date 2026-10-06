# teams

Search through Microsoft Teams chats or channels, triage unread or recent activity, draft follow-ups, and manage Planner tasks through connected Teams data.

Read the [complete installed instructions](../../bundles/34dc91417b870e0954d5cd774f62c51a9c5bd39fff9174f24f0388efcd0d3a81/skills/teams/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $teams for <your task and constraints>.`
- Cursor or Claude Code: `/teams <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/teams/skills/teams`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/teams/skills/teams`.
- Package source: `~/.codex/.tmp/plugins/plugins/teams`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-73aafbf1ad66`.
- Skill content SHA-256: `bd2c43351d60cde970585792937693a3fee989ca4af7179c32088d648c481cf0`.
- Support bundle: `34dc91417b870e0954d5cd774f62c51a9c5bd39fff9174f24f0388efcd0d3a81`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-73aafbf1ad66
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
