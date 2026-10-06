# morning-briefing

Generates a morning briefing that triages your inbox and previews your day using the Superhuman Mail MCP server — acting as an AI chief of staff. Use this skill whenever someone asks to "brief me on my day", "triage my inbox", "what's important in my email", "summarize my unread emails", "what do I need to deal with today", "chief of staff briefing", "morning update", "inbox summary", "what emails need my attention", "clear my inbox", or any variation of wanting a prioritized view of their email and calendar before they start working. Also trigger when someone says "I just woke up, what's going on" or "catch me up on my inbox". Trigger broadly — if someone wants to understand the state of their inbox or day at a glance, this skill should activate.

Read the [complete installed instructions](../../bundles/9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066/skills/morning-briefing/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $morning-briefing for <your task and constraints>.`
- Cursor or Claude Code: `/morning-briefing <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/morning-briefing`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/morning-briefing`.
- Package source: `~/.codex/.tmp/plugins/plugins/superhuman`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-f841ee8644d9`.
- Skill content SHA-256: `d959092858a8f9959ccc7efa2e53f02cc18411dff4164590ef0088b00c8e036d`.
- Support bundle: `9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-f841ee8644d9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
