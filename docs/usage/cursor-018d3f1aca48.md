# figma-code-connect

Creates and maintains Figma Code Connect template files that map Figma components to code snippets. Use when the user mentions Code Connect, Figma component mapping, design-to-code translation, or asks to create/update .figma.ts or .figma.js files.

Read the [complete installed instructions](../../bundles/7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20/skills/figma-code-connect/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-code-connect for <your task and constraints>.`
- Cursor or Claude Code: `/figma-code-connect <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/skills/figma-code-connect`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/skills/figma-code-connect`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `cursor-018d3f1aca48`.
- Skill content SHA-256: `3322e308e6e77beb8e690b0f53a1215c6d7f4966d6261aec56de61bc472cf08c`.
- Support bundle: `7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-018d3f1aca48
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
