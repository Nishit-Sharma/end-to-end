# sites-mcp

Build or update a Site-hosted MCP server and help users access its tools through the Site's plugin in ChatGPT or Codex.

Read the [complete installed instructions](../../bundles/3ed0ac7286b39bdeb7544c69a7e45e8c44e756c9d5b3c074c8be0e8f5e4364ab/skills/sites-mcp/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sites-mcp for <your task and constraints>.`
- Cursor or Claude Code: `/sites-mcp <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/sites/skills/sites-mcp`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75/skills/sites-mcp`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-b6d84836e3f9`.
- Skill content SHA-256: `e74040467139ec5f2fbe327ff8427c1102272caf7111d5a7011146faca1f6646`.
- Support bundle: `3ed0ac7286b39bdeb7544c69a7e45e8c44e756c9d5b3c074c8be0e8f5e4364ab`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-b6d84836e3f9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
