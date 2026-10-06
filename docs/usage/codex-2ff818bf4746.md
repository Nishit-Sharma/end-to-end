# chronograph-portfolio-company-one-pager

GP platform one-pager and investor report generator for private equity portfolio companies. Use this skill whenever a user asks to generate a company tearsheet, one-pager, investor report, portfolio overview, or company deep-dive — especially when they name a company or ask to "build a report", "create a one-pager", or "show me a tearsheet". Also trigger when the user asks to include commentary, quarterly updates, investment narratives, or any Investment Overview in the report output. This skill handles live data fetching via a connected MCP data source OR from an uploaded Excel model, metric formatting, AI-generated or model-sourced commentary, and rendering a fully styled HTML one-pager. Also trigger for LP quarterly updates, valuation summaries, and portco performance pages — any output that combines financials, valuation, and return data for a single portfolio company.

Read the [complete installed instructions](../../bundles/26e4b46c2bafdf61fb55b24eed76fdc21f4af942f4ad5da1f74cb63124d5258c/skills/chronograph-portfolio-company-one-pager/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $chronograph-portfolio-company-one-pager for <your task and constraints>.`
- Cursor or Claude Code: `/chronograph-portfolio-company-one-pager <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/chronograph-gp/skills/chronograph-portfolio-company-one-pager`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/chronograph-gp/skills/chronograph-portfolio-company-one-pager`.
- Package source: `~/.codex/.tmp/plugins/plugins/chronograph-gp`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-2ff818bf4746`.
- Skill content SHA-256: `f00adbfefdb1cb042f48be0f1b9431a565bc87a0df3d47051224eecdfef331e3`.
- Support bundle: `26e4b46c2bafdf61fb55b24eed76fdc21f4af942f4ad5da1f74cb63124d5258c`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-2ff818bf4746
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
