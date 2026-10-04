# figma

Use the Figma MCP server to fetch design context, screenshots, variables, and assets from Figma, and to translate Figma nodes into production code. Trigger when a task involves Figma URLs, node IDs, design-to-code implementation, or Figma MCP setup and troubleshooting.

Read the [complete installed instructions](../../bundles/0cefc757d0ebef2ba6a5f7d04cf8a3aaa88cef8e4b44cb3667407f783b02b936/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma for <your task and constraints>.`
- Cursor or Claude Code: `/figma <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/figma`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/figma`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/figma`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-59a93bace802`.
- Skill content SHA-256: `0cefc757d0ebef2ba6a5f7d04cf8a3aaa88cef8e4b44cb3667407f783b02b936`.
- Support bundle: `0cefc757d0ebef2ba6a5f7d04cf8a3aaa88cef8e4b44cb3667407f783b02b936`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-59a93bace802
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


