# gap-analysis

Data Room Gap Analysis skill for Datasite deal rooms. Use this skill whenever a sell-side deal team wants to audit what is missing, sparse, or incomplete in their data room before going live to buyers. Triggers include: "run a gap analysis", "what's missing from the data room", "check the data room coverage", "flag empty folders", "what haven't we uploaded yet", "data room readiness check", "find gaps before we go live", "are all the contracts in there", "check we have everything", or any request to assess completeness of the data room by section. Use this skill proactively whenever a deal team is preparing to launch a data room and wants to know what still needs to be uploaded or organised. Do not use for document quality issues such as PII or redaction (use document-quality-check), or for drafting Q&A responses (use bulk-qa-answers). author: Blueflame AI version: 1.0.0 mcp-server: datasite category: deal-management tags: [datasite, vdr, m&a, gap-analysis, completeness, blueflame]

Read the [complete installed instructions](../../bundles/c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5/skills/gap-analysis/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gap-analysis for <your task and constraints>.`
- Cursor or Claude Code: `/gap-analysis <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/datasite/skills/gap-analysis`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/datasite/skills/gap-analysis`.
- Package source: `~/.codex/.tmp/plugins/plugins/datasite`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-8a7e8754d90f`.
- Skill content SHA-256: `756ff6a869f267d5f1fa6ead394e6d01eb80d3127422638ec1c1cf2369f705c1`.
- Support bundle: `c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-8a7e8754d90f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
