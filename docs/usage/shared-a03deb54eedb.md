# twilio-security-hardening

Secure Twilio applications against common attacks. Covers credential management (API keys vs auth tokens), request validation (webhook signature verification), PCI DSS compliance, HIPAA account requirements, SMS pumping prevention, geo-permissions, and account isolation patterns. Use this skill when developers are building or deploying Twilio apps.

Read the [complete installed instructions](../../bundles/683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56/skills/twilio-security-hardening/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $twilio-security-hardening for <your task and constraints>.`
- Cursor or Claude Code: `/twilio-security-hardening <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/twilio-security-hardening`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit/skills/twilio-security-hardening`.
- Package source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-a03deb54eedb`.
- Skill content SHA-256: `c3c0f2af30f61136f6f759287cf3dd314752dc73cc80c38053c619eb23c7bcbb`.
- Support bundle: `683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-a03deb54eedb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
