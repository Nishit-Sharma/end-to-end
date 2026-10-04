# resend

Use when working with the Resend email API — sending transactional emails (single or batch), receiving inbound emails via webhooks, managing email templates, tracking delivery events, managing domains, contacts, broadcasts, webhooks, API keys, automations, events, viewing API request logs, or setting up the Resend SDK. Always use this skill when the user mentions Resend, even for simple tasks like "send an email with Resend" — the skill contains critical gotchas (idempotency keys, webhook verification, template variable syntax) that prevent common production issues.

Read the [complete installed instructions](../../bundles/9a508a3a1cd4a2552dc5366584bc02fe66585c8e7c2a55ca544d2851ce780e42/skills/resend/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $resend for <your task and constraints>.`
- Cursor or Claude Code: `/resend <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/resend/skills/resend`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471/skills/resend`.
- Package source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471`.
- Upstream repository: https://github.com/resend/resend-skills.
- Stable archive entry: `cursor-53ed498c8b85`.
- Skill content SHA-256: `b0b5f8f6fa3fcf013a3c5c4dba41b5ee1f21790e63cf5aaa26781406585626eb`.
- Support bundle: `9a508a3a1cd4a2552dc5366584bc02fe66585c8e7c2a55ca544d2851ce780e42`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-53ed498c8b85
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


