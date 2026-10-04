# vercel-agent

Vercel Agent guidance — AI-powered code review, incident investigation, and SDK installation. Automates PR analysis and anomaly debugging. Use when configuring or understanding Vercel's AI development tools.

Read the [complete installed instructions](../../bundles/da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295/skills/vercel-agent/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vercel-agent for <your task and constraints>.`
- Cursor or Claude Code: `/vercel-agent <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/vercel-agent__codex-cache__openai-curated__vercel__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/vercel/11c74d6b/skills/vercel-agent`.
- Package source: `~/.codex/plugins/cache/openai-curated/vercel/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-6c98b1a45acc`.
- Skill content SHA-256: `4ed17b86bdcab5cb171a9db99cb3014a4e5329cca4c0373d3170a3e86057bf47`.
- Support bundle: `da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-6c98b1a45acc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
