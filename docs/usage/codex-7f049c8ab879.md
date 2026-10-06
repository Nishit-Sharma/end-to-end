# meeting-scheduler

Handles end-to-end meeting scheduling using the Superhuman Mail MCP server — from finding available times to sending the invite or proposing times via email. Use this skill whenever someone asks to "schedule a meeting with [person]", "find a time to meet", "book a call", "set up a meeting", "when am I free to meet with [person]", "propose times to [person]", "send my availability", "create a meeting invite", "schedule a 1:1", "find overlap in our calendars", "reschedule my meeting with [person]", or any variation of coordinating a meeting. Also trigger when someone says "I need to find time with [person]", "can you check my calendar and suggest times", "set up a recurring sync", "block time for [task]", or when an email thread involves scheduling and the user wants to act on it. Trigger broadly — if someone needs help coordinating when people meet, this skill should activate.

Read the [complete installed instructions](../../bundles/9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066/skills/meeting-scheduler/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $meeting-scheduler for <your task and constraints>.`
- Cursor or Claude Code: `/meeting-scheduler <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/meeting-scheduler`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/meeting-scheduler`.
- Package source: `~/.codex/.tmp/plugins/plugins/superhuman`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-7f049c8ab879`.
- Skill content SHA-256: `f3203459ce15f8a508ec3f126077394cc7330436874ef2467e0f1bc57b1cc444`.
- Support bundle: `9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-7f049c8ab879
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
