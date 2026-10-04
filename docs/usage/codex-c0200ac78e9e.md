# google-drive

Use connected Google Drive as the single entrypoint for Drive, Docs, Sheets, and Slides work. Use when the user wants to find, fetch, organize, share, export, copy, or delete Drive files, or summarize and edit Google Docs, Google Sheets, and Google Slides through one unified Google Drive plugin.

Read the [complete installed instructions](../../bundles/0c979fce0a9b4f68f9b1e77997f330a340f8a2635e7da080fa573e68deb02698/skills/google-drive/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $google-drive for <your task and constraints>.`
- Cursor or Claude Code: `/google-drive <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/google-drive/skills/google-drive`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/google-drive/0.1.16/skills/google-drive`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/google-drive/0.1.16`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-c0200ac78e9e`.
- Skill content SHA-256: `257a277c5a7f172eea74a0aef461f871f647e0c565df6f2480244ec7cf4d5c95`.
- Support bundle: `0c979fce0a9b4f68f9b1e77997f330a340f8a2635e7da080fa573e68deb02698`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-c0200ac78e9e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
