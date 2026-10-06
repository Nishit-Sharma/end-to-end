# evaluate-skill

Evaluate a local Codex skill in engineer-friendly terms. Use when the user says "evaluate this skill", "give me an analysis of the game dev skill", "audit this skill", "why did this score that way", "what should I fix first", or asks for a skill-specific report before benchmarking it.

Read the [complete installed instructions](../../bundles/0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470/skills/evaluate-skill/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $evaluate-skill for <your task and constraints>.`
- Cursor or Claude Code: `/evaluate-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/evaluate-skill`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/evaluate-skill`.
- Package source: `~/.codex/.tmp/plugins/plugins/plugin-eval`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-7cfce88e2bbc`.
- Skill content SHA-256: `83efad8fce67d143bd5d63f06c0c1cc4a68fc2ac5d3e1ed981fdb0aff14bcac2`.
- Support bundle: `0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-7cfce88e2bbc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
