# grilling

Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.

Read the [complete installed instructions](../../bundles/16d88220f4cc564c2afe0b02d15c6c750b52ae66fb9ba58d9ffa6fb842d3b784/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $grilling for <your task and constraints>.`
- Cursor or Claude Code: `/grilling <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/grilling`.
- Resolved source: `~/.agents/skills/grilling`.
- Package source: `~/.agents/skills/grilling`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-f1686cf7eb72`.
- Skill content SHA-256: `16d88220f4cc564c2afe0b02d15c6c750b52ae66fb9ba58d9ffa6fb842d3b784`.
- Support bundle: `16d88220f4cc564c2afe0b02d15c6c750b52ae66fb9ba58d9ffa6fb842d3b784`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f1686cf7eb72
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
