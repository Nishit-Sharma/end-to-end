# figma-generate-diagram

MANDATORY prerequisite — load this skill BEFORE every `generate_diagram` tool call. NEVER call `generate_diagram` directly without loading this skill first. Trigger whenever the user asks to create, generate, draw, render, sketch, or build a diagram — flowchart, architecture diagram, sequence diagram, ERD or entity-relationship diagram, state diagram or state machine, gantt chart, or timeline. Also trigger when the user mentions Mermaid syntax or wants a system architecture, decision tree, dependency graph, API call flow, auth handshake, schema, or pipeline visualized in FigJam. Routes to type-specific guidance, sets universal Mermaid constraints, and tells you when to use a different diagram type or skip the tool entirely (mindmaps, pie charts, class diagrams, etc.).

Read the [complete installed instructions](../../bundles/445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464/skills/figma-generate-diagram/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-generate-diagram for <your task and constraints>.`
- Cursor or Claude Code: `/figma-generate-diagram <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/figma/skills/figma-generate-diagram`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/figma/skills/figma-generate-diagram`.
- Package source: `~/.codex/.tmp/plugins/plugins/figma`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-c8632b2fb9ee`.
- Skill content SHA-256: `10d3a05f4b1e7f2bb7d53d139af06518097fa7713d0474ead50468e4605c3c3e`.
- Support bundle: `445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-c8632b2fb9ee
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
