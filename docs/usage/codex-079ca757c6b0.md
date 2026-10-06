# excel-live-control

Control an open or active Microsoft Excel workbook through the ChatGPT add-in or connected session. Use when the user tags the Microsoft Excel app in Codex or follows up on an established live Excel task. Do not use for standalone spreadsheet files or Google Sheets.

Read the [complete installed instructions](../../bundles/c1eed4b15ac66bd437d1182b33764c6b70849b263c6deac64252d116bc3e0a1d/skills/excel-live-control/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $excel-live-control for <your task and constraints>.`
- Cursor or Claude Code: `/excel-live-control <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/spreadsheets/skills/excel-live-control`.
- Resolved source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/spreadsheets/skills/excel-live-control`.
- Package source: `~/.cache/codex-runtimes/codex-primary-runtime/plugins/openai-primary-runtime/plugins/spreadsheets`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-079ca757c6b0`.
- Skill content SHA-256: `d1886275b2a8e92fa96e7fe82715bc79e30f763aec29836b79c30f23c732cb66`.
- Support bundle: `c1eed4b15ac66bd437d1182b33764c6b70849b263c6deac64252d116bc3e0a1d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-079ca757c6b0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
