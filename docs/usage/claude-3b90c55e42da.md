# twilio-debugging-observability

Debug Twilio integrations and set up production observability. Covers the Console Debugger, Monitor Alerts API, Event Streams for error log streaming, status callback tracking, common error codes, and a systematic debugging workflow. Use this skill whenever a Twilio integration produces errors, messages fail to deliver, calls drop unexpectedly, or you need to set up monitoring for a production deployment.

Read the [complete installed instructions](../../bundles/683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56/skills/twilio-debugging-observability/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $twilio-debugging-observability for <your task and constraints>.`
- Cursor or Claude Code: `/twilio-debugging-observability <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/twilio-debugging-observability`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit/skills/twilio-debugging-observability`.
- Package source: `~/.codex/.tmp/plugins/plugins/twilio-developer-kit`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-3b90c55e42da`.
- Skill content SHA-256: `0b45656c42c40146f687f17ad835cf37646c86483d2452c5e7ad4de4842667f1`.
- Support bundle: `683dce9c0f888bdc3648f5c6ab5678751fd3ec7beaee3c2ae98a023cee7f4e56`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-3b90c55e42da
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
