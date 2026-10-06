# google-drive-comments

Write, reply to, and resolve Google Drive comments on Docs, Sheets, Slides, and Drive files with evidence-backed location context. Use when the user asks to leave comments, review a file with comments, respond to comment threads, or resolve Drive comments.

Read the [complete installed instructions](../../bundles/9210093b51db37a6138d4da0c07acf8ef94262e3ddd173b97d138725da5dce1b/skills/google-drive-comments/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $google-drive-comments for <your task and constraints>.`
- Cursor or Claude Code: `/google-drive-comments <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/google-drive/skills/google-drive-comments`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/google-drive/skills/google-drive-comments`.
- Package source: `~/.codex/.tmp/plugins/plugins/google-drive`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-0cb6ea6b8379`.
- Skill content SHA-256: `6023bb576b9637fa363f5d7f71eb03de183164d5f8c465f6f21c01f3e49b1b84`.
- Support bundle: `9210093b51db37a6138d4da0c07acf8ef94262e3ddd173b97d138725da5dce1b`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-0cb6ea6b8379
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
