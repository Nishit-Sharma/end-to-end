# slack-outgoing-message

Primary skill for composing, drafting, or refining any outbound Slack content. Use this whenever the task will require using `slack_send_message`, `slack_send_message_draft`, or `slack_create_canvas`. Use `slack` to read or analyze Slack context; use this skill to produce the final outgoing message.

Read the [complete installed instructions](../../bundles/ab7f5db92323c129620055d0392ba34060b8c40b2841c4cade6d84c2807c07a4/skills/slack-outgoing-message/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $slack-outgoing-message for <your task and constraints>.`
- Cursor or Claude Code: `/slack-outgoing-message <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/slack/skills/slack-outgoing-message`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/slack/skills/slack-outgoing-message`.
- Package source: `~/.codex/.tmp/plugins/plugins/slack`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-6a8b19a9469b`.
- Skill content SHA-256: `299e7fdf8347e82d9b9d5660c0bf01be9e62cde90a6c5ac2989cf706f29b1f2e`.
- Support bundle: `ab7f5db92323c129620055d0392ba34060b8c40b2841c4cade6d84c2807c07a4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-6a8b19a9469b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
