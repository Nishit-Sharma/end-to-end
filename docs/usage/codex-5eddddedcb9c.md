# outlook-email-task-extraction

Extract action items, deadlines, commitments, and owners from Outlook email threads and mailbox searches. Use when the user wants a task list from one thread, several related messages, or a mailbox slice, including who owes what and when.

Read the [complete installed instructions](../../bundles/054008f6da41de856136bcdafa77205945277460072b658a5a6f9e6cb0ddb04e/skills/outlook-email-task-extraction/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $outlook-email-task-extraction for <your task and constraints>.`
- Cursor or Claude Code: `/outlook-email-task-extraction <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/outlook-email/skills/outlook-email-task-extraction`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/outlook-email/skills/outlook-email-task-extraction`.
- Package source: `~/.codex/.tmp/plugins/plugins/outlook-email`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-5eddddedcb9c`.
- Skill content SHA-256: `bdb613266acf8ba5ab12a9cdf6aa81017217e25857d719668ab8a9830a32b79d`.
- Support bundle: `054008f6da41de856136bcdafa77205945277460072b658a5a6f9e6cb0ddb04e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-5eddddedcb9c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
