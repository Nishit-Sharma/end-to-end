# moody-s-rating-analysis

Produce a Rating Pitch Report for a company using Moody's GenAI MCP tools, delivered as a self-contained HTML file saved to disk. Use this skill whenever the user asks to create a rating pitch, rating pitch deck, credit pitch, rating presentation, rating pitch report, or rating HTML report. Also trigger when they ask for a comprehensive credit overview combining sector analysis, company financials, SWOT, peer comparison, and ESG into a single report or presentation. Trigger even if they just name a company and say "pitch deck", "rating deck", "credit deck", or "rating report".

Read the [complete installed instructions](../../bundles/c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd/skills/moody-s-rating-analysis/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $moody-s-rating-analysis for <your task and constraints>.`
- Cursor or Claude Code: `/moody-s-rating-analysis <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/moody-s/skills/moody-s-rating-analysis`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/moody-s/skills/moody-s-rating-analysis`.
- Package source: `~/.codex/.tmp/plugins/plugins/moody-s`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-c88df2e411b4`.
- Skill content SHA-256: `c6f23d4cfaa234cdbea24623baa199a1ec851baea134a82d0d208dafc67e6335`.
- Support bundle: `c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-c88df2e411b4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
