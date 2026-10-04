# building-mcp-server-on-cloudflare

Builds remote MCP (Model Context Protocol) servers on Cloudflare Workers with tools, OAuth authentication, and production deployment. Generates server code, configures auth providers, and deploys to Workers. Use when: user wants to "build MCP server", "create MCP tools", "remote MCP", "deploy MCP", add "OAuth to MCP", or mentions Model Context Protocol on Cloudflare. Also triggers on "MCP authentication" or "MCP deployment". Biases towards retrieval from Cloudflare docs over pre-trained knowledge.

Read the [complete installed instructions](../../bundles/fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6/skills/building-mcp-server-on-cloudflare/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $building-mcp-server-on-cloudflare for <your task and constraints>.`
- Cursor or Claude Code: `/building-mcp-server-on-cloudflare <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/building-mcp-server-on-cloudflare`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/cloudflare/skills/building-mcp-server-on-cloudflare`.
- Package source: `~/.codex/.tmp/plugins/plugins/cloudflare`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-d449134a96ad`.
- Skill content SHA-256: `bd2e219a849810c31b9d8abea150a8ead83297a7da9c663a2eb59dc085694d90`.
- Support bundle: `fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6`.
- Notices: `skills/agents-sdk/LICENSE.txt`, `skills/cloudflare/LICENSE.txt`, `skills/wrangler/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-d449134a96ad
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


