# sharepoint-spreadsheets

Edit SharePoint-hosted spreadsheet files while preserving workbook structure, formulas, and formatting. Use when the user wants to update a real spreadsheet in SharePoint rather than summarize extracted sheet text.

Read the [complete installed instructions](../../bundles/a90f77d92f6eca20bac2e8e72d9c58510da0ca49c6309fe1f3842ad5dc105071/skills/sharepoint-spreadsheets/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sharepoint-spreadsheets for <your task and constraints>.`
- Cursor or Claude Code: `/sharepoint-spreadsheets <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/sharepoint-spreadsheets`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/sharepoint/skills/sharepoint-spreadsheets`.
- Package source: `~/.codex/.tmp/plugins/plugins/sharepoint`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-0824d68f3a6a`.
- Skill content SHA-256: `32fb64a6a6b61dd444d176870c081ecf89969bc343cc7ccadefde0a3a4ff20e1`.
- Support bundle: `a90f77d92f6eca20bac2e8e72d9c58510da0ca49c6309fe1f3842ad5dc105071`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-0824d68f3a6a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
