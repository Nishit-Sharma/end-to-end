# outlook-calendar-shared-calendars

Safely write to delegated or shared Outlook calendars. Use when the user explicitly wants to create, update, respond to, cancel, delete, or add a small attachment to an event on a shared or delegated Outlook Calendar.

Read the [complete installed instructions](../../bundles/a20bacb576182760e3939fe64af1ddad06e250b887a9cad093b5d28475dbb17e/skills/outlook-calendar-shared-calendars/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $outlook-calendar-shared-calendars for <your task and constraints>.`
- Cursor or Claude Code: `/outlook-calendar-shared-calendars <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/outlook-calendar-shared-calendars`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/outlook-calendar/skills/outlook-calendar-shared-calendars`.
- Package source: `~/.codex/.tmp/plugins/plugins/outlook-calendar`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-c30da5ee1dac`.
- Skill content SHA-256: `0ba48a5b6daac4b9d682af42c379763c6e92796284f189ca8b0f82c6215da94b`.
- Support bundle: `a20bacb576182760e3939fe64af1ddad06e250b887a9cad093b5d28475dbb17e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-c30da5ee1dac
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
