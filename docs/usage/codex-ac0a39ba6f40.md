# chronograph-portfolio-company-one-pager

GP platform one-pager and investor report generator for private equity portfolio companies. Use this skill whenever a user asks to generate a company tearsheet, one-pager, investor report, portfolio overview, or company deep-dive — especially when they name a company or ask to "build a report", "create a one-pager", or "show me a tearsheet". Also trigger when the user asks to include commentary, quarterly updates, investment narratives, or any Investment Overview in the report output. This skill handles live data fetching via a connected MCP data source OR from an uploaded Excel model, metric formatting, AI-generated or model-sourced commentary, and rendering a fully styled HTML one-pager. Also trigger for LP quarterly updates, valuation summaries, and portco performance pages — any output that combines financials, valuation, and return data for a single portfolio company.

Read the [complete installed instructions](../../bundles/4c4ea72610ed1de694eac565c872c526b0326a8ec411219276229ca65c9250fc/skills/chronograph-portfolio-company-one-pager/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $chronograph-portfolio-company-one-pager for <your task and constraints>.`
- Cursor or Claude Code: `/chronograph-portfolio-company-one-pager <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/chronograph-lp/skills/chronograph-portfolio-company-one-pager`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/chronograph-lp/skills/chronograph-portfolio-company-one-pager`.
- Package source: `~/.codex/.tmp/plugins/plugins/chronograph-lp`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-ac0a39ba6f40`.
- Skill content SHA-256: `266e5425411d56e41ffbffa858f04b0c368230cfcb32010a6800603634d6fbe7`.
- Support bundle: `4c4ea72610ed1de694eac565c872c526b0326a8ec411219276229ca65c9250fc`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-ac0a39ba6f40
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
