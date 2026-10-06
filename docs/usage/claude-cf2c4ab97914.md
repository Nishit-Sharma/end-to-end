# workflow-from-chats

Extract durable working preferences from recent Cursor chats and convert them into skills, rules, or workflow docs. Use when asked to learn preferences, mine feedback, personalize workflows, or generate team/person-specific agent guidance.

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/workflow-from-chats/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $workflow-from-chats for <your task and constraints>.`
- Cursor or Claude Code: `/workflow-from-chats <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/workflow-from-chats`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/workflow-from-chats`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-cf2c4ab97914`.
- Skill content SHA-256: `03b69f1babdcdf2b16c5dd710c4e8a72af5f152167d7ce20046f7520c086862d`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-cf2c4ab97914
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
