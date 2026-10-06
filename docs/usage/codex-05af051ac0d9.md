# Spreadsheets

Use skill when user requests to create, modify, analyze, visualize, or work with spreadsheet files (`.xlsx`, `.xls`, `.csv`, `.tsv`) or Google Sheets with formulas, formatting, charts, tables, and recalculation. Do not use for live controlling Microsoft Excel app or a live Excel session.

Read the [complete installed instructions](../../bundles/c1eed4b15ac66bd437d1182b33764c6b70849b263c6deac64252d116bc3e0a1d/skills/spreadsheets/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $Spreadsheets for <your task and constraints>.`
- Cursor or Claude Code: `/Spreadsheets <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/spreadsheets/skills/spreadsheets`.
- Resolved source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/spreadsheets/skills/spreadsheets`.
- Package source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/spreadsheets`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-05af051ac0d9`.
- Skill content SHA-256: `139842846bce07cf45087e323e0231c3baab8955c09df4a7ca0c81b0841e218f`.
- Support bundle: `c1eed4b15ac66bd437d1182b33764c6b70849b263c6deac64252d116bc3e0a1d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-05af051ac0d9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
