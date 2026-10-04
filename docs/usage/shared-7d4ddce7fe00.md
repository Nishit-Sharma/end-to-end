# pair-agent

Pair a remote AI agent with your browser. One command generates a setup key and prints instructions the other agent can follow to connect. Works with OpenClaw, Hermes, Codex, Cursor, or any agent that can make HTTP requests. The remote agent gets its own tab with scoped access (read+write by default, admin on request). Use when asked to "pair agent", "connect agent", "share browser", "remote browser", "let another agent use my browser", or "give browser access". (gstack) Voice triggers (speech-to-text aliases): "pair agent", "connect agent", "share my browser", "remote browser access".

Read the [complete installed instructions](../../bundles/39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c/.openclaw/skills/gstack-pair-agent/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $pair-agent for <your task and constraints>.`
- Cursor or Claude Code: `/pair-agent <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/pair-agent__gstack-harness__.openclaw`.
- Resolved source: `~/.agents/skills/gstack/.openclaw/skills/gstack-pair-agent`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-7d4ddce7fe00`.
- Skill content SHA-256: `c4f2c64e31806c7990c72bfca252baec21e4e63b4021c06004029593eba1d373`.
- Support bundle: `39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-7d4ddce7fe00
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
