# google-sheets

Analyze and edit connected Google Sheets with range precision. Use when the user wants to create Google Sheets, find a spreadsheet, inspect tabs or ranges, search rows, plan formulas, create or repair charts, clean or restructure tables, write concise summaries, or make explicit cell-range updates.

Read the [complete installed instructions](../../bundles/0c979fce0a9b4f68f9b1e77997f330a340f8a2635e7da080fa573e68deb02698/skills/google-sheets/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $google-sheets for <your task and constraints>.`
- Cursor or Claude Code: `/google-sheets <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/google-drive/skills/google-sheets`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/google-drive/0.1.16/skills/google-sheets`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/google-drive/0.1.16`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-6c05c92436ca`.
- Skill content SHA-256: `8dd7d6079003b50bc8f89348e6bd3a19a853b10dbb4220092cfd7995714b026c`.
- Support bundle: `0c979fce0a9b4f68f9b1e77997f330a340f8a2635e7da080fa573e68deb02698`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-6c05c92436ca
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
