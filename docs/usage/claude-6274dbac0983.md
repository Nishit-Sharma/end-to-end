# deal-tracker

Builds a relationship or deal summary using the Superhuman Mail MCP server — pulling together all email history, read receipts, and calendar interactions with a specific person or company to act as a lightweight CRM. Use this skill whenever someone asks to "show me all communication with [person/company]", "what's the status of my deal with [company]", "give me a relationship summary for [person]", "when did I last talk to [person]", "pull up everything about [company]", "track this deal", "who haven't I followed up with", "show me engagement on emails I sent to [person]", "CRM view of [person]", "what's my communication history with [person]", or any variation of wanting a consolidated view of a relationship or deal. Trigger broadly — if someone wants to understand the full picture of their interactions with a person or company, this skill should activate.

Read the [complete installed instructions](../../bundles/9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066/skills/deal-tracker/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $deal-tracker for <your task and constraints>.`
- Cursor or Claude Code: `/deal-tracker <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/deal-tracker`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/deal-tracker`.
- Package source: `~/.codex/.tmp/plugins/plugins/superhuman`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-6274dbac0983`.
- Skill content SHA-256: `64988bfd0d5a640b834c9d0793e1b3eefaabbb2f5eeaf6a656319eb456a30e5c`.
- Support bundle: `9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-6274dbac0983
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
