# twilio-sendgrid-inbound-parse

Receive inbound email via SendGrid Inbound Parse webhook. Covers MX record setup, parsed vs raw mode, handling attachments, and common pitfalls. Use when building email-to-app workflows like support ticket creation or email processing pipelines. Requires a SendGrid API key (SG.-prefix) — not applicable to the Twilio Email API (comms.twilio.com).

Read the [complete installed instructions](../../bundles/683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56/skills/twilio-sendgrid-inbound-parse/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $twilio-sendgrid-inbound-parse for <your task and constraints>.`
- Cursor or Claude Code: `/twilio-sendgrid-inbound-parse <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit/skills/twilio-sendgrid-inbound-parse`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit/skills/twilio-sendgrid-inbound-parse`.
- Package source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-87452f3a3de7`.
- Skill content SHA-256: `663c517d9df3f8eb3bb03cdb686f2884bcdedcdb3b1ef44e73c7303b83c55cca`.
- Support bundle: `683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-87452f3a3de7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
