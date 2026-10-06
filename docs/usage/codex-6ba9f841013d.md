# building-ai-agent-on-cloudflare

Builds AI agents on Cloudflare using the Agents SDK with state management, real-time WebSockets, scheduled tasks, tool integration, and chat capabilities. Generates production-ready agent code deployed to Workers. Use when: user wants to "build an agent", "AI agent", "chat agent", "stateful agent", mentions "Agents SDK", needs "real-time AI", "WebSocket AI", or asks about agent "state management", "scheduled tasks", or "tool calling". Biases towards retrieval from Cloudflare docs over pre-trained knowledge.

Read the [complete installed instructions](../../bundles/fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6/skills/building-ai-agent-on-cloudflare/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $building-ai-agent-on-cloudflare for <your task and constraints>.`
- Cursor or Claude Code: `/building-ai-agent-on-cloudflare <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/cloudflare/skills/building-ai-agent-on-cloudflare`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/cloudflare/skills/building-ai-agent-on-cloudflare`.
- Package source: `~/.codex/.tmp/plugins/plugins/cloudflare`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-6ba9f841013d`.
- Skill content SHA-256: `4295dc998227bbbb63ac5c575abee846d08ec3a28fcf744bd28b274fd3d52480`.
- Support bundle: `fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6`.
- Notices: `skills/agents-sdk/LICENSE.txt`, `skills/cloudflare/LICENSE.txt`, `skills/wrangler/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-6ba9f841013d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
