# figma-use

**MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it causes common, hard-to-debug failures. Trigger whenever the user wants to perform a write action or a unique read action that requires JavaScript execution in the Figma file context — e.g. create/edit/delete nodes, set up variables or tokens, build components and variants, modify auto-layout or fills, bind variables to properties, or inspect file structure programmatically.

Read the [complete installed instructions](../../bundles/803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94/skills-figquery/figma-use/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-use for <your task and constraints>.`
- Cursor or Claude Code: `/figma-use <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills-figquery/figma-use`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills-figquery/figma-use`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `cursor-c1db2212f7ab`.
- Skill content SHA-256: `4674a198ad8af762693b4692e571182f6a55e354096702577e62af65c93e7e15`.
- Support bundle: `803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-c1db2212f7ab
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
