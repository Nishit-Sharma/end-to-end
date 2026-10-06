# outlook-email

Triage Outlook mail, extract tasks, clean up subscriptions, draft responses, and route shared mailbox work. Use when the user asks to inspect an Outlook inbox or thread, summarize open actions and deadlines, clean up newsletters, draft replies or forwards, organize mailbox follow-up work, or act on a delegated/shared Outlook mailbox.

Read the [complete installed instructions](../../bundles/054008f6da41de856136bcdafa77205945277460072b658a5a6f9e6cb0ddb04e/skills/outlook-email/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $outlook-email for <your task and constraints>.`
- Cursor or Claude Code: `/outlook-email <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/outlook-email/skills/outlook-email`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/outlook-email/skills/outlook-email`.
- Package source: `~/.codex/.tmp/plugins/plugins/outlook-email`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-4a95bb181c0c`.
- Skill content SHA-256: `03e236a4c2ae799185c203d0f2ea9270f5b7c7b4aa3cddf737f5909475c5f797`.
- Support bundle: `054008f6da41de856136bcdafa77205945277460072b658a5a6f9e6cb0ddb04e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-4a95bb181c0c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
