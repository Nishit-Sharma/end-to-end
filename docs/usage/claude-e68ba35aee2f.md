# vdr-index-setup

VDR Index Setup skill for Datasite deal rooms. Use this skill whenever a user wants to create, propose, design, or set up a Virtual Data Room (VDR) index or folder structure for a deal. Triggers include: "set up a data room", "create a VDR index", "build a deal room structure", "prepare the index", "set up the fileroom", "I need a data room for [deal/company]", or any request to organise or structure documents for due diligence. Also triggers when a user wants to replicate an existing deal room structure or import an index from a spreadsheet or reference deal. This skill MUST be used whenever the user is starting a new deal room or wants to customise the folder hierarchy before documents are uploaded. Do not use to audit or review an existing data room — use gap-analysis, document-quality-check, or risk-analysis-audit for that. author: Blueflame AI version: 1.0.0 mcp-server: datasite category: deal-management tags: [datasite, vdr, m&a, index, folder-structure, setup]

Read the [complete installed instructions](../../bundles/c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5/skills/vdr-index-setup/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vdr-index-setup for <your task and constraints>.`
- Cursor or Claude Code: `/vdr-index-setup <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/vdr-index-setup`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/datasite/skills/vdr-index-setup`.
- Package source: `~/.codex/.tmp/plugins/plugins/datasite`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-e68ba35aee2f`.
- Skill content SHA-256: `96b3d4f563be3b9efeb80876078ca0472a13ba7169e282910b59d6695955e3f0`.
- Support bundle: `c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-e68ba35aee2f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
