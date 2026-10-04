# moody-s-company-analysis

Use when the user asks for Moody's company profiles, ownership, ratings, credit opinions, financial statements, filings, peers, research, or credit-risk analysis for a company.

Read the [complete installed instructions](../../bundles/c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd/skills/moody-s-company-analysis/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $moody-s-company-analysis for <your task and constraints>.`
- Cursor or Claude Code: `/moody-s-company-analysis <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/moody-s-company-analysis`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/moody-s/skills/moody-s-company-analysis`.
- Package source: `~/.codex/.tmp/plugins/plugins/moody-s`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-5b939ed330d2`.
- Skill content SHA-256: `1d7fb7b03bd24e34a67ba6dac79fc2a36df1dfc4bf7b773ad0755644a24ab1ad`.
- Support bundle: `c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-5b939ed330d2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
