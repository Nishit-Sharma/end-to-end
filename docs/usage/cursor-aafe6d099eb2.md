# knowledge-capture

Transform conversations and discussions into structured documentation pages in Notion. Captures insights, decisions, and knowledge from chat context with proper organization and linking.

Read the [complete installed instructions](../../bundles/e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94/skills/knowledge-capture/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $knowledge-capture for <your task and constraints>.`
- Cursor or Claude Code: `/knowledge-capture <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735/skills/knowledge-capture`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735/skills/knowledge-capture`.
- Package source: `~/.cursor/plugins/cache/cursor-public/notion-workspace/cf1324609edba6d617164f1dec138aeb43f26735`.
- Upstream repository: https://github.com/makenotion/cursor-notion-plugin.
- Stable archive entry: `cursor-aafe6d099eb2`.
- Skill content SHA-256: `2b1231f9e95751477c059ae506ffe95a7c2246cc505f2f19c490e43b5c189edd`.
- Support bundle: `e121663210d3515241703bf4ab2a2744e63add5a2eb13d31dec99e4a5633ad94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-aafe6d099eb2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
