# figma-use-figjam

This skill helps agents use Figma's use_figma MCP tool in the FigJam context. Can be used alongside figma-use which has foundational context for using the use_figma tool.

Read the [complete installed instructions](../../bundles/803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94/skills/figma-use-figjam/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-use-figjam for <your task and constraints>.`
- Cursor or Claude Code: `/figma-use-figjam <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/figma-use-figjam__cursor-plugin__cache__cursor-public__figma__7f6562c4900fafb46e5e8fd3cc8ced954779bab3`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills/figma-use-figjam`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `shared-fc414f2c7d3c`.
- Skill content SHA-256: `a5d6175bcbb88402466b8ad71b2be36966266150f8929a69b5d58877aba43015`.
- Support bundle: `803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-fc414f2c7d3c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
