# plugin-eval

Help engineers evaluate a local skill or plugin, explain why it scored that way, show what to fix first, measure real token usage, benchmark starter scenarios, or decide what to run next. Use when the user says things like "evaluate this skill", "give me an analysis of the game dev skill", "why did this score that way", "what should I fix first", "measure the real token usage of this skill", or "what should I run next?".

Read the [complete installed instructions](../../bundles/0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470/skills/plugin-eval/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $plugin-eval for <your task and constraints>.`
- Cursor or Claude Code: `/plugin-eval <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/plugin-eval`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/plugin-eval`.
- Package source: `~/.codex/.tmp/plugins/plugins/plugin-eval`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-2e1fa0d40fb4`.
- Skill content SHA-256: `1b205eb9203d1c4960e7ac51809a3439f58f3604c9aa2d85287d5ab72a767629`.
- Support bundle: `0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-2e1fa0d40fb4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
