# outlook-calendar-daily-brief

Build polished one-day Outlook Calendar briefs. Use when the user asks for today, tomorrow, or a specific date summary with an agenda, conflict flags, free windows, remaining-meeting readouts, or a calendar brief, and Outlook Calendar is available.

Read the [complete installed instructions](../../bundles/a20bacb576182760e3939fe64af1ddad06e250b887a9cad093b5d28475dbb17e/skills/outlook-calendar-daily-brief/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $outlook-calendar-daily-brief for <your task and constraints>.`
- Cursor or Claude Code: `/outlook-calendar-daily-brief <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/outlook-calendar-daily-brief`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/outlook-calendar/skills/outlook-calendar-daily-brief`.
- Package source: `~/.codex/.tmp/plugins/plugins/outlook-calendar`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-bfa85d94457f`.
- Skill content SHA-256: `603ea2b9ab4f38c1526c784c9b856a01e5db373501efd3c558ee1c07e06b2c60`.
- Support bundle: `a20bacb576182760e3939fe64af1ddad06e250b887a9cad093b5d28475dbb17e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-bfa85d94457f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
