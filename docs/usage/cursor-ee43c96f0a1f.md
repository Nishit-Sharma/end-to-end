# X MCP guide

ALWAYS read this when a user connects the X plugin or any X MCP, before using any X connection, and again on any X error. Do not call an X tool until this file has been read in the current turn. On first connect, send the user the capabilities message defined here. Estimate the cost of every X call before making it and confirm with the user before anything expensive.

Read the [complete installed instructions](../../bundles/a91ad53221292d17ae8ad87100403e0b8ba112c91eb7dd9aeccded9b67e59907/skills/x-api-mcp-guide/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $X MCP guide for <your task and constraints>.`
- Cursor or Claude Code: `/X MCP guide <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/x/skills/x-api-mcp-guide`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/x/bdf7aa355337897f167153e05069aca505dae17c/skills/x-api-mcp-guide`.
- Package source: `~/.cursor/plugins/cache/cursor-public/x/bdf7aa355337897f167153e05069aca505dae17c`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-ee43c96f0a1f`.
- Skill content SHA-256: `f18b115c8c7d127b00af9cc3e0c3fd9d6b6a793f83fc3210893fe75609b8fcd8`.
- Support bundle: `a91ad53221292d17ae8ad87100403e0b8ba112c91eb7dd9aeccded9b67e59907`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-ee43c96f0a1f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


