# slack-reply-drafting

Draft Slack replies from available context. Use when the user wants help finding messages that likely need a response and preparing reply drafts.

Read the [complete installed instructions](../../bundles/ab7f5db92323c129620055d0392ba34060b8c40b2841c4cade6d84c2807c07a4/skills/slack-reply-drafting/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $slack-reply-drafting for <your task and constraints>.`
- Cursor or Claude Code: `/slack-reply-drafting <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/slack-reply-drafting`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/slack/skills/slack-reply-drafting`.
- Package source: `~/.codex/.tmp/plugins/plugins/slack`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-1153ac9b780e`.
- Skill content SHA-256: `df2e98a81fb743e4fae3fad32b092ef72dfb29525760adae27f733993a97c7e2`.
- Support bundle: `ab7f5db92323c129620055d0392ba34060b8c40b2841c4cade6d84c2807c07a4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-1153ac9b780e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
