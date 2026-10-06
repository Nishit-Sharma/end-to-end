# slack-notification-triage

Triage recent Slack activity into a priority queue or task list for the user.

Read the [complete installed instructions](../../bundles/ab7f5db92323c129620055d0392ba34060b8c40b2841c4cade6d84c2807c07a4/skills/slack-notification-triage/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $slack-notification-triage for <your task and constraints>.`
- Cursor or Claude Code: `/slack-notification-triage <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/slack-notification-triage`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/slack/skills/slack-notification-triage`.
- Package source: `~/.codex/.tmp/plugins/plugins/slack`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-b8c5be541ab7`.
- Skill content SHA-256: `233e677d66c5eb99a0728a31be45dcf0de832857d6d1d20038683d15a9f51a99`.
- Support bundle: `ab7f5db92323c129620055d0392ba34060b8c40b2841c4cade6d84c2807c07a4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-b8c5be541ab7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
