# moody-s-sector-brief

Produce a Sector Brief HTML report for any industry sector using Moody's GenAI MCP tools and web research. Use this skill whenever the user asks to analyze a sector, write a sector report, do an industry analysis, create a sector overview, or generate a sector deep-dive. Trigger even if they just name a sector and mention "analysis", "overview", "outlook", "report", or "deep-dive". Also trigger for phrases like "what's happening in the retail sector" or "give me a sector breakdown for aerospace".

Read the [complete installed instructions](../../bundles/c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd/skills/moody-s-sector-brief/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $moody-s-sector-brief for <your task and constraints>.`
- Cursor or Claude Code: `/moody-s-sector-brief <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/moody-s/skills/moody-s-sector-brief`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/moody-s/skills/moody-s-sector-brief`.
- Package source: `~/.codex/.tmp/plugins/plugins/moody-s`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-a0bca5691011`.
- Skill content SHA-256: `9d4ed4fc7eafb42b358c1eb96f2e825086b0069ad2d83f982e635b33bacad7c1`.
- Support bundle: `c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-a0bca5691011
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
