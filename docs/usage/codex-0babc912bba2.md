# airtable-cli

Lists bases, reads and writes records, manages tables and fields, filters and searches data in Airtable via the `airtable-mcp` CLI. Use when the task involves Airtable data or the user mentions airtable-mcp, bases, tables, records, or fields.

Read the [complete installed instructions](../../bundles/a16be2378b5c51ff0398abcef2b0925a7af4805764a897f9c1dc1c357d6453fe/skills/airtable-cli/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $airtable-cli for <your task and constraints>.`
- Cursor or Claude Code: `/airtable-cli <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/airtable/skills/airtable-cli`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/airtable/skills/airtable-cli`.
- Package source: `~/.codex/.tmp/plugins/plugins/airtable`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-0babc912bba2`.
- Skill content SHA-256: `265031534cd47b7951359b27a507c3fc4b1a231f1d4f30b5c13df540a7eaada2`.
- Support bundle: `a16be2378b5c51ff0398abcef2b0925a7af4805764a897f9c1dc1c357d6453fe`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-0babc912bba2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
