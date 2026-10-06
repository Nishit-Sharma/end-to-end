# google-drive

Use connected Google Drive as the single entrypoint for Drive, Docs, Sheets, and Slides work. Use when the user wants to find, fetch, organize, share, export, copy, or delete Drive files, or summarize and edit Google Docs, Google Sheets, and Google Slides through one unified Google Drive plugin.

Read the [complete installed instructions](../../bundles/9210093b51db37a6138d4da0c07acf8ef94262e3ddd173b97d138725da5dce1b/skills/google-drive/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $google-drive for <your task and constraints>.`
- Cursor or Claude Code: `/google-drive <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/google-drive/skills/google-drive`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/google-drive/skills/google-drive`.
- Package source: `~/.codex/.tmp/plugins/plugins/google-drive`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-356ca2de1a91`.
- Skill content SHA-256: `c0cab7c62860ecb3d2c59843c721dc8006d289eae1483e04947bab45fa758963`.
- Support bundle: `9210093b51db37a6138d4da0c07acf8ef94262e3ddd173b97d138725da5dce1b`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-356ca2de1a91
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
