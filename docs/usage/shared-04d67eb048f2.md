# figma-create-design-system-rules

Generates custom design system rules for the user's codebase. Use when user says "create design system rules", "generate rules for my project", "set up design rules", "customize design system guidelines", or wants to establish project-specific conventions for Figma-to-code workflows. Requires Figma MCP server connection.

Read the [complete installed instructions](../../bundles/350a6e74b9fef1c4f369d74d16ab962ac00d3c86fa38011540151a2238a97a57/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-create-design-system-rules for <your task and constraints>.`
- Cursor or Claude Code: `/figma-create-design-system-rules <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/figma-create-design-system-rules`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/figma-create-design-system-rules`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/figma-create-design-system-rules`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-04d67eb048f2`.
- Skill content SHA-256: `350a6e74b9fef1c4f369d74d16ab962ac00d3c86fa38011540151a2238a97a57`.
- Support bundle: `350a6e74b9fef1c4f369d74d16ab962ac00d3c86fa38011540151a2238a97a57`.
- Notices: `LICENSE.TXT`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-04d67eb048f2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


