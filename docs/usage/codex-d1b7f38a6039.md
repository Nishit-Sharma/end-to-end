# chronograph-cashflow-forecast

Forecast private capital cashflows for existing portfolios using Chronograph MCP data and a Takahashi-Alexander style model. Use when Codex needs to analyze or forecast LP-level contributions, distributions, NAV, unfunded exposure, net cashflows, or Excel-style cashflow forecast outputs from existing Chronograph funds, commitments, groups, or portfolios.

Read the [complete installed instructions](../../bundles/4c4ea72610ed1de694eac565c872c526b0326a8ec411219276229ca65c9250fc/skills/chronograph-cashflow-forecast/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $chronograph-cashflow-forecast for <your task and constraints>.`
- Cursor or Claude Code: `/chronograph-cashflow-forecast <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/chronograph-lp/skills/chronograph-cashflow-forecast`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/chronograph-lp/skills/chronograph-cashflow-forecast`.
- Package source: `~/.codex/.tmp/plugins/plugins/chronograph-lp`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d1b7f38a6039`.
- Skill content SHA-256: `fdcb68fb38234e167a583c51e17b7e4e91a736dfc84aa0abec5aabe22aaefa5c`.
- Support bundle: `4c4ea72610ed1de694eac565c872c526b0326a8ec411219276229ca65c9250fc`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d1b7f38a6039
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
