# outlook-email-subscription-cleanup

Clean up Outlook newsletters and recurring subscription email safely. Use when the user wants to unsubscribe, separate newsletters from human mail, move recurring senders into folders, or organize low-signal subscription traffic without losing important messages.

Read the [complete installed instructions](../../bundles/054008f6da41de856136bcdafa77205945277460072b658a5a6f9e6cb0ddb04e/skills/outlook-email-subscription-cleanup/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $outlook-email-subscription-cleanup for <your task and constraints>.`
- Cursor or Claude Code: `/outlook-email-subscription-cleanup <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/outlook-email-subscription-cleanup`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/outlook-email/skills/outlook-email-subscription-cleanup`.
- Package source: `~/.codex/.tmp/plugins/plugins/outlook-email`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-728c20aafa0c`.
- Skill content SHA-256: `1a298155052687887f4f1260ca6de61a0620fab85afb54e49776c374836720ca`.
- Support bundle: `054008f6da41de856136bcdafa77205945277460072b658a5a6f9e6cb0ddb04e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-728c20aafa0c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
