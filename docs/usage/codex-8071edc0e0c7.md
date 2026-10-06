# batch-draft-writer

Drafts multiple email replies or follow-ups in batch using the Superhuman Mail MCP server — processing your inbox in bulk rather than one email at a time. Use this skill whenever someone asks to "draft replies to my unread emails", "respond to all my emails", "write follow-ups for my meetings this week", "batch draft responses", "draft emails for all threads that need a reply", "auto-draft my inbox", "help me respond to everything", "write follow-up emails based on my meetings", "process my inbox", "draft responses to these threads", or any variation of wanting multiple emails drafted at once. Also trigger when someone says "I have a bunch of emails to respond to", "help me get through my inbox", "draft a mail merge", "send personalized emails to these people", or wants to create multiple drafts from a single prompt. Trigger broadly — if someone wants more than one email drafted, this skill should activate.

Read the [complete installed instructions](../../bundles/9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066/skills/batch-draft-writer/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $batch-draft-writer for <your task and constraints>.`
- Cursor or Claude Code: `/batch-draft-writer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/batch-draft-writer`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/batch-draft-writer`.
- Package source: `~/.codex/.tmp/plugins/plugins/superhuman`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-8071edc0e0c7`.
- Skill content SHA-256: `c68adc3daf468291781a580e85031eeef308f720b28b14bb176ca886a41baca8`.
- Support bundle: `9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-8071edc0e0c7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
