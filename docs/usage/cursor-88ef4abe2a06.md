# figma-use-slides

This skill helps agents use Figma's use_figma MCP tool in the Slides context. Can be used alongside figma-use which has foundational context for using the use_figma tool.

Read the [complete installed instructions](../../bundles/7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20/skills-figquery/figma-use-slides/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-use-slides for <your task and constraints>.`
- Cursor or Claude Code: `/figma-use-slides <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/skills-figquery/figma-use-slides`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/skills-figquery/figma-use-slides`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `cursor-88ef4abe2a06`.
- Skill content SHA-256: `e3f1ad752802d7f8b4e79cfa1ef1a226275ea43452e06fc449d3da1f3a57f08e`.
- Support bundle: `7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-88ef4abe2a06
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
