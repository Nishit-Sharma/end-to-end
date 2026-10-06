# evaluate-plugin

Evaluate a local Codex plugin in engineer-friendly language. Use when the user says "evaluate this plugin", "audit this plugin", "why did this score that way", "what should I fix first", "help me benchmark this plugin", or asks for a plugin-wide report before comparing versions.

Read the [complete installed instructions](../../bundles/0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470/skills/evaluate-plugin/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $evaluate-plugin for <your task and constraints>.`
- Cursor or Claude Code: `/evaluate-plugin <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/evaluate-plugin`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/evaluate-plugin`.
- Package source: `~/.codex/.tmp/plugins/plugins/plugin-eval`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-fa53dd90ee08`.
- Skill content SHA-256: `69b06fadeb0f84d5f444dadc8d8c1c8c16c3ade6856d95a111661a8619c6ce4d`.
- Support bundle: `0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-fa53dd90ee08
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
