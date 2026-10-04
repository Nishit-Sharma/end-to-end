# notion-knowledge-capture

Capture conversations and decisions into structured Notion pages; use when turning chats/notes into wiki entries, how-tos, decisions, or FAQs with proper linking.

Read the [complete installed instructions](../../bundles/58d604c13424814b13e9c0bf94a97cb9759eda0b2d7ffe4489e5cbebb6b6bc5d/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-knowledge-capture for <your task and constraints>.`
- Cursor or Claude Code: `/notion-knowledge-capture <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/notion-knowledge-capture__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/notion-knowledge-capture`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/notion-knowledge-capture`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-d37bcee58da0`.
- Skill content SHA-256: `58d604c13424814b13e9c0bf94a97cb9759eda0b2d7ffe4489e5cbebb6b6bc5d`.
- Support bundle: `58d604c13424814b13e9c0bf94a97cb9759eda0b2d7ffe4489e5cbebb6b6bc5d`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-d37bcee58da0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


