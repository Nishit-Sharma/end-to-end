# twilio-sms-send-message

SMS and MMS deep-dive reference. Covers SMS-specific error codes, message filtering troubleshooting ("Messages Being Filtered or Blocked?" diagnostic checklist), MMS media support (US/CA/AU only), and SMS pumping indicators. For sending SMS, use twilio-send-message instead. Use this skill only when debugging SMS delivery issues or needing SMS-specific details not in the consolidated send skill.

Read the [complete installed instructions](../../bundles/683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56/skills/twilio-sms-send-message/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $twilio-sms-send-message for <your task and constraints>.`
- Cursor or Claude Code: `/twilio-sms-send-message <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/twilio-sms-send-message`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit/skills/twilio-sms-send-message`.
- Package source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-d83605af7b08`.
- Skill content SHA-256: `fdb240341d03986bb4f6cb1d0bb3bf2fbaa17f996e0926594bc6b7897963a52e`.
- Support bundle: `683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-d83605af7b08
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
