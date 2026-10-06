# notion-knowledge-capture

Capture conversations and decisions into structured Notion pages; use when turning chats/notes into wiki entries, how-tos, decisions, or FAQs with proper linking.

Read the [complete installed instructions](../../bundles/1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4/skills/notion-knowledge-capture/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-knowledge-capture for <your task and constraints>.`
- Cursor or Claude Code: `/notion-knowledge-capture <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/notion-knowledge-capture__archive__53d732b17e7f`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4/skills/notion-knowledge-capture`.
- Package source: `~/.local/share/personal-ai-skills/bundles/1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-46a1e39e0b56`.
- Skill content SHA-256: `53d732b17e7f46c8ea0aa68128d5099c73befa2bd9704e76705a1407940cd194`.
- Support bundle: `1dcc19385d641d8bbc010e756ac58414dddc62fd33a17b31880fa4c0f89ea8b4`.
- Notices: `skills/notion-knowledge-capture/LICENSE.txt`, `skills/notion-meeting-intelligence/LICENSE.txt`, `skills/notion-research-documentation/LICENSE.txt`, `skills/notion-spec-to-implementation/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-46a1e39e0b56
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
