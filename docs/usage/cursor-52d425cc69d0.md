# figma-generate-diagram

MANDATORY prerequisite — load this skill BEFORE every `generate_diagram` tool call. NEVER call `generate_diagram` directly without loading this skill first. Trigger whenever the user asks to create, generate, draw, render, sketch, or build a diagram — flowchart, architecture diagram, sequence diagram, ERD or entity-relationship diagram, state diagram or state machine, gantt chart, or timeline. Also trigger when the user mentions Mermaid syntax or wants a system architecture, decision tree, dependency graph, API call flow, auth handshake, schema, or pipeline visualized in FigJam. Routes to type-specific guidance, sets universal Mermaid constraints, and tells you when to use a different diagram type or skip the tool entirely (mindmaps, pie charts, class diagrams, etc.).

Read the [complete installed instructions](../../bundles/7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20/skills-figquery/figma-generate-diagram/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-generate-diagram for <your task and constraints>.`
- Cursor or Claude Code: `/figma-generate-diagram <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/skills-figquery/figma-generate-diagram`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/skills-figquery/figma-generate-diagram`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `cursor-52d425cc69d0`.
- Skill content SHA-256: `c6365ea7fef050d8b04fc895e8b421e9dd4ced9fa94f782e4e84c0e91a942dee`.
- Support bundle: `7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-52d425cc69d0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
