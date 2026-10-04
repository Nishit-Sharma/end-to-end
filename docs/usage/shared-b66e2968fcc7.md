# research

Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent.

Read the [complete installed instructions](../../bundles/ef4b8277ce404f082f032735b1a72e37c8727ca9ca5c3b1758487c65bb8226cf/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $research for <your task and constraints>.`
- Cursor or Claude Code: `/research <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/research`.
- Resolved source: `~/.agents/skills/research`.
- Package source: `~/.agents/skills/research`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-b66e2968fcc7`.
- Skill content SHA-256: `ef4b8277ce404f082f032735b1a72e37c8727ca9ca5c3b1758487c65bb8226cf`.
- Support bundle: `ef4b8277ce404f082f032735b1a72e37c8727ca9ca5c3b1758487c65bb8226cf`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-b66e2968fcc7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
