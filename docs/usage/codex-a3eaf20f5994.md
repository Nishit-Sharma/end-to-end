# twilio-messaging-channel-advisor

Planning skill that helps the developer pick the right Twilio messaging channel — SMS, MMS, RCS, or WhatsApp — for a given use case. Qualifies intent across content type, geography, use case (marketing / notifications / OTP / support), cost model, and brand presence. Use when the developer asks "which channel should I use", "SMS vs RCS vs WhatsApp", mentions a country or region, asks about branded messaging, rich content, or fallback — and proactively when the developer says "send SMS" but their use case (rich content, international reach, branded experience) would benefit from a different channel.

Read the [complete installed instructions](../../bundles/683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56/skills/twilio-messaging-channel-advisor/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $twilio-messaging-channel-advisor for <your task and constraints>.`
- Cursor or Claude Code: `/twilio-messaging-channel-advisor <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit/skills/twilio-messaging-channel-advisor`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit/skills/twilio-messaging-channel-advisor`.
- Package source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-a3eaf20f5994`.
- Skill content SHA-256: `1902a03a7733e2f07071a2d96b738971081e0ce1defd9f603ee95298cf983341`.
- Support bundle: `683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-a3eaf20f5994
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
