# outlook-email-inbox-triage

Triage an Outlook inbox into actionable buckets such as urgent, needs reply soon, waiting, and FYI using connected Outlook data. Use when the user asks to triage the inbox, rank what needs attention, find what still needs a reply, or separate important mail from noise.

Read the [complete installed instructions](../../bundles/054008f6da41de856136bcdafa77205945277460072b658a5a6f9e6cb0ddb04e/skills/outlook-email-inbox-triage/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $outlook-email-inbox-triage for <your task and constraints>.`
- Cursor or Claude Code: `/outlook-email-inbox-triage <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/outlook-email/skills/outlook-email-inbox-triage`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/outlook-email/skills/outlook-email-inbox-triage`.
- Package source: `~/.codex/.tmp/plugins/plugins/outlook-email`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-f6e569aa23fa`.
- Skill content SHA-256: `1aae3703bfb2173000cbe452963fdb3a24e1a4ddccbd3479e1e6cc23767a2c35`.
- Support bundle: `054008f6da41de856136bcdafa77205945277460072b658a5a6f9e6cb0ddb04e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-f6e569aa23fa
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
