# outlook-calendar

Handle Outlook Calendar workflows, including delegated/shared calendar writes. Use when the user asks for schedule understanding, availability checks, meeting scheduling, intelligent rescheduling, meeting prep, reminder updates, RSVP responses, recurring maintenance, travel coordination, deadline planning, or safe create, update, reschedule, respond, attach, delete, or cancel changes with timezone-aware event times and attendee validation.

Read the [complete installed instructions](../../bundles/a20bacb576182760e3939fe64af1ddad06e250b887a9cad093b5d28475dbb17e/skills/outlook-calendar/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $outlook-calendar for <your task and constraints>.`
- Cursor or Claude Code: `/outlook-calendar <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/outlook-calendar`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/outlook-calendar/skills/outlook-calendar`.
- Package source: `~/.codex/.tmp/plugins/plugins/outlook-calendar`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-a590dd2b174e`.
- Skill content SHA-256: `b5a1c4aaa5db0268b0cf9a4d1b4bb83e1f8c8c9c163c000417d23313f3040eb3`.
- Support bundle: `a20bacb576182760e3939fe64af1ddad06e250b887a9cad093b5d28475dbb17e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-a590dd2b174e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
