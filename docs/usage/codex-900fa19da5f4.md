# document-quality-check

Document Quality Check skill for Datasite deal rooms. Use this skill whenever a deal team wants to audit document quality before going live to buyers. Triggers include: "check document quality", "flag bad documents", "find password protected files", "check for blank documents", "PII check", "redaction review", "find corrupted files", "document audit", "quality check the data room", "are there any blank or broken files", "check for unredacted personal data", or any request to verify that documents in the data room are complete, accessible, and safe to share. Use this skill proactively before a data room goes live. Do not use for renaming files (use smart-file-renaming) or for identifying missing sections (use gap-analysis). author: Blueflame AI version: 1.0.0 mcp-server: datasite category: deal-management tags: [datasite, vdr, m&a, document-quality, pii, redaction, blueflame]

Read the [complete installed instructions](../../bundles/c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5/skills/document-quality-check/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $document-quality-check for <your task and constraints>.`
- Cursor or Claude Code: `/document-quality-check <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/datasite/skills/document-quality-check`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/datasite/skills/document-quality-check`.
- Package source: `~/.codex/.tmp/plugins/plugins/datasite`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-900fa19da5f4`.
- Skill content SHA-256: `33fa25766d809e076751a84125d10b4761d25654134102056ccf822ff9ff5be6`.
- Support bundle: `c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-900fa19da5f4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
