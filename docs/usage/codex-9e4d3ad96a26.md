# moody-s-earnings-brief

Produce an Earnings Call Summary HTML report for 2–5 companies using Moody's GenAI MCP tools. Use this skill whenever the user asks to summarize earnings calls, generate an earnings call summary, analyze earnings transcripts across peers, or create an earnings call report. Trigger even if they just name companies and mention "earnings" or "transcript".

Read the [complete installed instructions](../../bundles/c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd/skills/moody-s-earnings-brief/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $moody-s-earnings-brief for <your task and constraints>.`
- Cursor or Claude Code: `/moody-s-earnings-brief <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/moody-s/skills/moody-s-earnings-brief`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/moody-s/skills/moody-s-earnings-brief`.
- Package source: `~/.codex/.tmp/plugins/plugins/moody-s`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-9e4d3ad96a26`.
- Skill content SHA-256: `b818ed2f65187a922f749bcbe5116ad99b5285233428973c38876e9376a55c1c`.
- Support bundle: `c4d4b9399ce5adcc129ce728fd79eb5d5ec79afab565fb9be78f747bb79466dd`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-9e4d3ad96a26
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
