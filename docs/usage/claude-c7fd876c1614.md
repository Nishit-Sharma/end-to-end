# moody-s-issuer-brief

Produce a comprehensive Issuer Brief HTML report for a company using Moody's GenAI MCP tools. Use this skill whenever the user asks to create an Issuer Brief, company profile report, credit memo, investment book, or comprehensive company analysis. Also trigger when they ask for a report combining company overview, financials, peer comparison, industry overview, strategic developments, management, credit profile, risks, and ESG into a single document. Trigger even if they just name a company and say "Issuer Brief", "info book", "company book", "credit book", or "full company report".

Read the [complete installed instructions](../../bundles/c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd/skills/moody-s-issuer-brief/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $moody-s-issuer-brief for <your task and constraints>.`
- Cursor or Claude Code: `/moody-s-issuer-brief <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/moody-s-issuer-brief`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/moody-s/skills/moody-s-issuer-brief`.
- Package source: `~/.codex/.tmp/plugins/plugins/moody-s`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-c7fd876c1614`.
- Skill content SHA-256: `7dbcc1ff9d92e871a690b068a7798f38635e779d79f4946309b6cd9a01fda39e`.
- Support bundle: `c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-c7fd876c1614
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
