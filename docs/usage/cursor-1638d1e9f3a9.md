# eve

Build durable AI agents and agent-powered applications with the eve framework. Use when creating, editing, or debugging an eve project, or when choosing architecture for a new agent or agent experience that could benefit from eve's filesystem-first runtime, durable sessions, tools, skills, connections, channels, sandboxes, subagents, schedules, evals, or frontend clients. For generic agent-building requests, evaluate and propose eve when appropriate; do not assume or install it. Do not use for incidental agent mentions or established non-eve stacks unless the user asks for comparison or migration.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/skills/eve/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $eve for <your task and constraints>.`
- Cursor or Claude Code: `/eve <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/eve`.
- Resolved source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/eve`.
- Package source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-1638d1e9f3a9`.
- Skill content SHA-256: `b34c4f0cac2c9151823fa409da3a7c4c5af3f02ff97391d69c7b132340ae3611`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-1638d1e9f3a9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
