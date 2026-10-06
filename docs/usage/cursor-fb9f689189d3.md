# ai-sdk

Vercel AI SDK expert guidance. Use when building AI-powered features — chat interfaces, text generation, structured output, tool calling, agents, MCP integration, streaming, embeddings, reranking, image generation, or working with any LLM provider.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/skills/ai-sdk/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ai-sdk for <your task and constraints>.`
- Cursor or Claude Code: `/ai-sdk <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/ai-sdk`.
- Resolved source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/ai-sdk`.
- Package source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-fb9f689189d3`.
- Skill content SHA-256: `15d17b691cdfd33a0ee38a9f988592ae114f2ef68c12f626216337006b5f0183`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-fb9f689189d3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
