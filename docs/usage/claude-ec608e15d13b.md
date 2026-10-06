# bulk-qa-answers

Bulk Q&A Answers skill for Datasite deal rooms. Use this skill whenever a sell-side deal team wants to answer multiple buyer questions at once, generate AI draft responses from VDR content, produce a Q&A tracker spreadsheet, or build a Q&A management dashboard. Triggers include: "answer the Q&A", "draft responses to buyer questions", "process the question list", "generate Q&A tracker", "answer all questions", "bulk answer", "Q&A management dashboard", "respond to diligence questions", or any request to systematically work through a list of buyer questions using data room content as the source. Use this skill proactively whenever a buyer has submitted questions and the deal team wants AI-assisted drafting. Do not use for individual one-off questions outside a structured Q&A process. Do not draft answers from general knowledge — all responses must come from the data room. author: Blueflame AI version: 1.0.0 mcp-server: datasite category: deal-management tags: [datasite, vdr, m&a, q-and-a, due-diligence, blueflame]

Read the [complete installed instructions](../../bundles/c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5/skills/bulk-qa-answers/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $bulk-qa-answers for <your task and constraints>.`
- Cursor or Claude Code: `/bulk-qa-answers <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/bulk-qa-answers`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/datasite/skills/bulk-qa-answers`.
- Package source: `~/.codex/.tmp/plugins/plugins/datasite`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-ec608e15d13b`.
- Skill content SHA-256: `741461e35d24411877cb0a91be4fd68f24c0d5abb5df5bd20e5cf57c51fb695a`.
- Support bundle: `c79c2da0774a7394413bddf5125126c13889ad65d7c8b21e9d3a7e78a0f2f5b5`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-ec608e15d13b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
