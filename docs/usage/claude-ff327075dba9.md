# risk-analysis-audit

Risk Analysis Audit skill for Datasite deal rooms. Use this skill whenever a sell-side deal team wants to audit, review, or flag risks across a data room before going live. Triggers include: "run a risk audit", "flag risks in the data room", "risk review", "what are the risks in this deal", "audit the data room", "risk analysis", "flag issues before we go live", "what should we fix before launch", or any request to analyse deal risk by workstream (Tax, Finance, Legal, HR, IP, Commercial, Regulatory, ESG). Use this skill proactively whenever the user is preparing a data room for launch and wants a structured view of what might concern a buyer. Do not use for document quality issues like PII or redaction (use document-quality-check), or for identifying missing sections (use gap-analysis). author: Blueflame AI version: 1.0.0 mcp-server: datasite category: deal-management tags: [datasite, vdr, m&a, risk, audit, blueflame]

Read the [complete installed instructions](../../bundles/c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5/skills/risk-analysis-audit/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $risk-analysis-audit for <your task and constraints>.`
- Cursor or Claude Code: `/risk-analysis-audit <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/risk-analysis-audit`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/datasite/skills/risk-analysis-audit`.
- Package source: `~/.codex/.tmp/plugins/plugins/datasite`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-ff327075dba9`.
- Skill content SHA-256: `5770b1ccf679d0a63ae600cd1c062d1efe2a2715138e382801a4ccf984a488c1`.
- Support bundle: `c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-ff327075dba9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
