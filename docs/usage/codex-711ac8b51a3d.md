# metric-pack-designer

Design custom metric packs for plugin-eval so teams can add local evaluation rubrics that emit schema-compatible checks and metrics. Use when the user wants their own evaluation criteria or visualizations.

Read the [complete installed instructions](../../bundles/0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470/skills/metric-pack-designer/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $metric-pack-designer for <your task and constraints>.`
- Cursor or Claude Code: `/metric-pack-designer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/metric-pack-designer`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/plugin-eval/skills/metric-pack-designer`.
- Package source: `~/.codex/.tmp/plugins/plugins/plugin-eval`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-711ac8b51a3d`.
- Skill content SHA-256: `bf44fe9b18f312819ad4cf20085aefb75d1f85ea0308f4e8f8fe011f480a1e9f`.
- Support bundle: `0a2d0a7012b6fa8c6d1413701276ca8655cfc9d553d89c132901306fa4d57470`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-711ac8b51a3d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
