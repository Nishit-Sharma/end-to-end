# superhuman-mail

Use Superhuman Mail MCP for email and calendar workflows such as searching inboxes, reading threads, drafting or sending mail, managing labels, checking read statuses, finding availability, and creating or updating events.

Read the [complete installed instructions](../../bundles/9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066/skills/superhuman-mail/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $superhuman-mail for <your task and constraints>.`
- Cursor or Claude Code: `/superhuman-mail <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/superhuman-mail`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superhuman/skills/superhuman-mail`.
- Package source: `~/.codex/.tmp/plugins/plugins/superhuman`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d965abec9bda`.
- Skill content SHA-256: `2f519866cce7497a6e1bedda9a95e013b27d5591e83955e27327fa07386ceceb`.
- Support bundle: `9c72dc7748dfa03b2768d787bde2870b1a4b4661f7261fe5a525811f0ebbe066`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d965abec9bda
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
