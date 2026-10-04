# email-best-practices

Use when building email features, emails going to spam, high bounce rates, setting up SPF/DKIM/DMARC authentication, implementing email capture, ensuring compliance (CAN-SPAM, GDPR, CASL), handling webhooks, retry logic, making emails accessible (alt text, headings, contrast, screen readers), or deciding transactional vs marketing.

Read the [complete installed instructions](../../bundles/9a508a3a1cd4a2552dc5366584bc02fe66585c8e7c2a55ca544d2851ce780e42/skills/email-best-practices/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $email-best-practices for <your task and constraints>.`
- Cursor or Claude Code: `/email-best-practices <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471/skills/email-best-practices`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471/skills/email-best-practices`.
- Package source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471`.
- Upstream repository: https://github.com/resend/resend-skills.
- Stable archive entry: `cursor-6bacf05b011e`.
- Skill content SHA-256: `d430b9c3cbd4816f2a685ad7bad40fb6c06633c90947888e63e796f4924191fe`.
- Support bundle: `9a508a3a1cd4a2552dc5366584bc02fe66585c8e7c2a55ca544d2851ce780e42`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-6bacf05b011e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


