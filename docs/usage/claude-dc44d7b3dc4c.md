# diagram

Turn an English description (or mermaid source) into a diagram triplet: the source, an editable .excalidraw file you can open on excalidraw.com, and rendered SVG + PNG (clean mermaid style; the .excalidraw carries the hand-drawn aesthetic). Fully offline. Use when asked to "make a diagram", "draw the architecture", "create a flowchart", "diagram this", or "visualize this flow". (gstack)

Read the [complete installed instructions](../../bundles/39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c/.cursor/skills/gstack-diagram/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $diagram for <your task and constraints>.`
- Cursor or Claude Code: `/diagram <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/diagram`.
- Resolved source: `~/.agents/skills/gstack/.cursor/skills/gstack-diagram`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `claude-dc44d7b3dc4c`.
- Skill content SHA-256: `518d9738cd301dac2be5ebba0ec66b4ca2df5b8a1a5f0d64a4a0c56a10c4065f`.
- Support bundle: `39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-dc44d7b3dc4c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
